// POST /api/concierge-log — 每次 AI 咨询结束时写一行来源台账；用户确认转人工时再发一封内部提醒邮件。
// 台账：审核库 docs/inquiry-sources.tsv（唯一台账，7 个字段），需要 LEDGER_GITHUB_TOKEN（只授权该仓库 contents 写入）。
// 邮件：Resend，需要 RESEND_API_KEY 和 CONCIERGE_MAIL_FROM（已验证域名的发件地址）。
// 写入和邮件都只含：日期、渠道、来源、药品页、咨询类型、状态。不含姓名、联系方式、病情、对话原文。
// 任何一项没配置就跳过，不报错给用户。
'use strict';
const core = require('./_concierge-core.js');
const REPO = process.env.LEDGER_REPO || 'LEOZHAO333/japanmed-ai-review-hub';
const PATH = 'docs/inquiry-sources.tsv';
const seen = new Map();   // 单实例去重：同一会话只写一次台账、只发一次邮件

function done(res, body) { res.statusCode = 200; res.setHeader('Content-Type', 'application/json; charset=utf-8'); res.setHeader('Cache-Control', 'no-store'); res.end(JSON.stringify(body)); }
async function readBody(req) {
  if (req.body && typeof req.body === 'object') return req.body;
  if (typeof req.body === 'string') { try { return JSON.parse(req.body); } catch (e) { return {}; } }
  let s = ''; for await (const c of req) { s += c; if (s.length > 4000) break; }
  try { return JSON.parse(s || '{}'); } catch (e) { return {}; }
}
async function appendLedger(row) {
  const token = process.env.LEDGER_GITHUB_TOKEN;
  if (!token) return 'skipped';
  const url = `https://api.github.com/repos/${REPO}/contents/${PATH}`;
  const h = { authorization: 'Bearer ' + token, accept: 'application/vnd.github+json', 'user-agent': 'japanmedai-concierge' };
  const line = core.LEDGER_KEYS.map(k => row[k]).join('\t');
  for (let i = 0; i < 2; i++) {          // 并发冲突时最多再试一次
    const g = await fetch(url, { headers: h });
    if (!g.ok) return 'get_' + g.status;
    const f = await g.json();
    let cur = Buffer.from(f.content || '', 'base64').toString('utf8');
    if (!cur.endsWith('\n')) cur += '\n';
    const p = await fetch(url, { method: 'PUT', headers: h, body: JSON.stringify({ message: 'AI 咨询管家：来源台账 +1 行', content: Buffer.from(cur + line + '\n', 'utf8').toString('base64'), sha: f.sha }) });
    if (p.ok) return 'ok';
    if (p.status !== 409) return 'put_' + p.status;
  }
  return 'conflict';
}
async function mail(row, code) {
  const key = process.env.RESEND_API_KEY, from = process.env.CONCIERGE_MAIL_FROM;
  if (!key || !from) return 'skipped';
  const to = process.env.CONCIERGE_MAIL_TO || 'wenteng33333@gmail.com';
  const body = [
    '官网 AI 咨询管家有一位访客选择了人工沟通。',
    '',
    '时间：' + new Date().toISOString().replace('T', ' ').slice(0, 16) + ' UTC',
    '来源：' + row.source,
    '咨询类型：' + row.inquiry_type,
    '涉及药品页：' + (row.source_detail ? core.BASE + row.source_detail : '无'),
    '转人工原因：' + (code ? code + ' ' + (core.HNAME[code] || '') : '用户主动'),
    '',
    '访客已被引导添加官方微信 Japanyao111 或发邮件，验证消息写“官网+药名/事项”。',
    '本邮件不含姓名、联系方式或病情。转人工不等于可以办理：处方药、管制药、跨境寄送先按药品和目的地规定核实。',
  ].join('\n');
  const r = await fetch('https://api.resend.com/emails', { method: 'POST', headers: { authorization: 'Bearer ' + key, 'content-type': 'application/json' }, body: JSON.stringify({ from, to: [to], subject: '[官网AI咨询] 新的人工沟通请求｜' + row.inquiry_type, text: body }) });
  return r.ok ? 'ok' : 'mail_' + r.status;
}

module.exports = async function handler(req, res) {
  if (req.method !== 'POST') { res.statusCode = 405; return res.end(); }
  if (process.env.CONCIERGE_ENABLED !== '1') return done(res, { ok: true, ledger: 'disabled', mail: 'disabled' });
  const b = await readBody(req);
  const sid = String(b.sid || '').slice(0, 40);
  if (!/^[A-Za-z0-9-]{8,40}$/.test(sid)) return done(res, { ok: false });
  const prev = seen.get(sid) || {};
  const row = core.ledgerRow(b);
  const code = /^H-\d\d$/.test(b.code || '') ? b.code : '';
  const out = { ok: true, ledger: 'dup', mail: 'none' };
  try {
    if (b.notify && !prev.mailed) { out.mail = await mail(row, code); prev.mailed = true; }
    if (!prev.logged) { out.ledger = await appendLedger(row); prev.logged = true; }
  } catch (e) { out.ok = false; }
  seen.set(sid, prev); if (seen.size > 5000) seen.clear();
  return done(res, out);
};
