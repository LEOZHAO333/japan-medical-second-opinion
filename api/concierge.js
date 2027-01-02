// POST /api/concierge — 官网 AI 咨询管家（药品知识优先版，第一阶段）
// 默认关闭：只有在 Vercel 环境变量 CONCIERGE_ENABLED=1 且 ANTHROPIC_API_KEY 已设置时才调用模型。
// 关闭、额度用完或出错时都返回 fallback，页面显示官方微信和邮箱。不做自动重试。
// 不记录对话内容；不收集姓名、联系方式、病情。
'use strict';
const core = require('./_concierge-core.js');

const MODEL = process.env.CONCIERGE_MODEL || 'claude-sonnet-5-5';
const MAX_TEXT = 300;           // 单条用户输入上限（字）
const MAX_TURNS = 6;            // 带给模型的最近轮数
const PER_IP_PER_HOUR = Number(process.env.CONCIERGE_IP_HOURLY || 40);
const hits = new Map();         // 单实例内的简单限流；跨实例的总额度靠 Claude Console 月度上限

function json(res, code, body) {
  res.statusCode = code;
  res.setHeader('Content-Type', 'application/json; charset=utf-8');
  res.setHeader('Cache-Control', 'no-store');
  res.end(JSON.stringify(body));
}
function fallback(res, reason) { return json(res, 200, { kind: 'fallback', text: core.TEXT.fallback, links: [], reason }); }
function limited(ip) {
  const now = Date.now(), h = 3600e3;
  const xs = (hits.get(ip) || []).filter(t => now - t < h);
  xs.push(now); hits.set(ip, xs);
  if (hits.size > 5000) hits.clear();
  return xs.length > PER_IP_PER_HOUR;
}
async function readBody(req) {
  if (req.body && typeof req.body === 'object') return req.body;
  let s = '';
  for await (const c of req) { s += c; if (s.length > 20000) break; }
  try { return JSON.parse(s || '{}'); } catch (e) { return {}; }
}

module.exports = async function handler(req, res) {
  if (req.method !== 'POST') return json(res, 405, { error: 'POST only' });
  const origin = req.headers.origin || '';
  if (origin && !/^https:\/\/(www\.)?japanmedai\.com$/.test(origin) && !/\.vercel\.app$/.test(origin)) return json(res, 403, { error: 'origin' });
  const body = await readBody(req);
  const text = String(body.text || '').trim().slice(0, MAX_TEXT);
  if (!text) return json(res, 400, { error: 'empty' });

  const r = core.resolve(text);
  const pre = core.localCode(text, r);
  if (pre) return json(res, 200, Object.assign(core.compose(text, r, null), { detail: r.us.length === 1 ? r.us[0] : '' }));

  if (process.env.CONCIERGE_ENABLED !== '1' || !process.env.ANTHROPIC_API_KEY) return fallback(res, 'disabled');
  const ip = String(req.headers['x-forwarded-for'] || '').split(',')[0].trim() || 'unknown';
  if (limited(ip)) return json(res, 200, { kind: 'fallback', text: '提问有点频繁，请稍后再试。也可以通过官方微信 Japanyao111 或邮箱 wenteng33333@gmail.com 联系我们。', links: [], reason: 'rate' });

  // 只带最近几轮用户原话，不带模型回答，避免把历史里的错误继续放大
  const hist = (Array.isArray(body.history) ? body.history : []).filter(x => typeof x === 'string').slice(-MAX_TURNS).map(x => x.slice(0, MAX_TEXT));
  const messages = [];
  hist.forEach(h => { messages.push({ role: 'user', content: h }); messages.push({ role: 'assistant', content: '{"route":"chat","handoff":null,"reply":"（已回答）","faq_ids":[]}' }); });
  messages.push({ role: 'user', content: core.userTurn(text, r) });

  let m = null;
  try {
    const ctl = new AbortController();
    const timer = setTimeout(() => ctl.abort(), 20000);
    const resp = await fetch('https://api.anthropic.com/v1/messages', {
      method: 'POST', signal: ctl.signal,
      headers: { 'content-type': 'application/json', 'x-api-key': process.env.ANTHROPIC_API_KEY, 'anthropic-version': '2023-06-01' },
      body: JSON.stringify({ model: MODEL, max_tokens: 400, system: [{ type: 'text', text: core.SYS, cache_control: { type: 'ephemeral' } }], messages }),
    });
    clearTimeout(timer);
    if (!resp.ok) return fallback(res, 'api_' + resp.status);   // 含额度用完、限流、服务繁忙：一律不重试
    const data = await resp.json();
    m = core.parseModelJSON((data.content || []).filter(c => c.type === 'text').map(c => c.text).join(''));
  } catch (e) {
    return fallback(res, 'error');
  }
  if (!m) return fallback(res, 'parse');
  const out = core.compose(text, r, m);
  if (out.viol) delete out.viol;
  return json(res, 200, Object.assign(out, { detail: out.detail || (r.us.length === 1 ? r.us[0] : '') }));
};
