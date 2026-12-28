/* JapanMed AI 官网 AI 咨询管家（第一阶段：药品知识优先，不收集病情和联系方式）
 * 用法：<script src="/assets/jmai-concierge.js" defer></script>
 * 接口：POST /api/concierge（回答），POST /api/concierge-log（来源台账、转人工提醒）
 * 页面里的文字一律用 textContent 写入，不拼接 HTML。 */
(function () {
  'use strict';
  if (window.__jmaiConcierge) return; window.__jmaiConcierge = true;
  var SRC_OPTS = ['微信公众号', '知乎', '百度/搜索引擎', 'AI 搜索（豆包、ChatGPT 等）', '朋友介绍', '老客户', '其他'];
  var CONTACT = '官方微信 Japanyao111，或邮箱 wenteng33333@gmail.com';
  function sid() { try { var s = sessionStorage.getItem('jmai_c_sid'); if (!s) { s = 'c' + Date.now().toString(36) + Math.random().toString(36).slice(2, 10); sessionStorage.setItem('jmai_c_sid', s); } return s; } catch (e) { return 'c' + Date.now().toString(36) + Math.random().toString(36).slice(2, 10); } }
  function sourceGuess() {
    var q = new URLSearchParams(location.search); var p = (q.get('src') || q.get('utm_source') || '').toLowerCase();
    var map = [[/wechat|weixin|mp|gzh|公众号/, '微信公众号'], [/zhihu|知乎/, '知乎'], [/baidu|google|bing|yahoo|sogou|360|search/, '百度/搜索引擎'], [/chatgpt|openai|doubao|perplexity|kimi|deepseek|gemini|claude|copilot|ai/, 'AI 搜索（豆包、ChatGPT 等）'], [/friend|referral/, '朋友介绍']];
    for (var i = 0; i < map.length; i++) if (p && map[i][0].test(p)) return map[i][1];
    var host = ''; try { host = new URL(document.referrer).hostname; } catch (e) { }
    if (!host || /japanmedai\.com$/.test(host)) return '';
    if (/weixin\.qq\.com/.test(host)) return '微信公众号';
    if (/zhihu\.com/.test(host)) return '知乎';
    if (/baidu|google|bing|yahoo|sogou|so\.com|duckduckgo/.test(host)) return '百度/搜索引擎';
    if (/chatgpt|openai|doubao|perplexity|kimi|deepseek|gemini|claude|copilot/.test(host)) return 'AI 搜索（豆包、ChatGPT 等）';
    return '其他';
  }
  var S = { history: [], busy: false, source: sourceGuess(), srcAsked: false, row: null, sent: false, handed: false };
  if (S.source) S.srcAsked = true;
  function upsert(info) {
    if (!S.row) S.row = { source: S.source || '不详', source_detail: '', inquiry_type: '', status: 'AI已答复' };
    if (S.source) S.row.source = S.source;
    if (info.detail && !S.row.source_detail) S.row.source_detail = info.detail;
    if (info.type) S.row.inquiry_type = info.type;
    if (info.status) S.row.status = info.status;
  }
  function sendLog(notify, code) {
    if (!S.row || S.sent) return;
    var body = JSON.stringify({ sid: sid(), notify: !!notify, code: code || '', source: S.row.source, source_detail: S.row.source_detail, inquiry_type: S.row.inquiry_type || '其他', status: S.row.status });
    S.sent = true;
    if (!notify && navigator.sendBeacon) { navigator.sendBeacon('/api/concierge-log', new Blob([body], { type: 'application/json' })); return; }
    fetch('/api/concierge-log', { method: 'POST', headers: { 'content-type': 'application/json' }, body: body, keepalive: true }).catch(function () { });
  }
  addEventListener('pagehide', function () { sendLog(false); });
  document.addEventListener('visibilitychange', function () { if (document.visibilityState === 'hidden') sendLog(false); });

  var css = '.jc-btn{position:fixed;right:18px;bottom:18px;z-index:9998;border:0;border-radius:999px;padding:12px 18px;background:#00a86b;color:#fff;font:600 16px/1.2 system-ui,sans-serif;box-shadow:0 6px 18px rgba(0,0,0,.18);cursor:pointer;min-height:48px}' +
    '.jc-box{position:fixed;right:18px;bottom:78px;z-index:9999;width:min(380px,calc(100vw - 24px));height:min(560px,calc(100vh - 110px));display:flex;flex-direction:column;background:#fff;color:#10231b;border:2px solid #d5e6de;border-radius:18px;box-shadow:0 12px 32px rgba(0,0,0,.2);font:15px/1.6 system-ui,sans-serif}' +
    '.jc-box[hidden]{display:none}.jc-hd{padding:10px 14px;background:#00a86b;color:#fff;border-radius:16px 16px 0 0;display:flex;justify-content:space-between;align-items:center}.jc-hd b{font-size:16px}.jc-x{background:none;border:0;color:#fff;font-size:22px;cursor:pointer;min-width:44px;min-height:44px}' +
    '.jc-note{font-size:12px;color:#4d6359;padding:6px 14px;border-bottom:1px solid #d5e6de}.jc-log{flex:1;overflow-y:auto;padding:12px;display:flex;flex-direction:column;gap:10px}' +
    '.jc-m{max-width:90%;padding:8px 12px;border-radius:14px;white-space:pre-wrap;overflow-wrap:anywhere}.jc-u{align-self:flex-end;background:#00a86b;color:#fff}.jc-a{align-self:flex-start;background:#f4faf7;border:1px solid #d5e6de}.jc-a a{color:#00704a;font-weight:600}.jc-h{border:2px solid #00704a}.jc-sos{background:#c62828;color:#fff;border:0;font-weight:600}' +
    '.jc-chips{display:flex;flex-wrap:wrap;gap:6px;align-self:flex-start;max-width:95%}.jc-chips button{border:1px solid #d5e6de;background:#fff;border-radius:999px;padding:6px 12px;font:inherit;font-size:14px;cursor:pointer;min-height:40px}' +
    '.jc-f{display:flex;gap:6px;padding:10px;border-top:1px solid #d5e6de}.jc-f input{flex:1;font:inherit;font-size:16px;border:2px solid #d5e6de;border-radius:12px;padding:8px 10px;min-width:0}.jc-f button{border:0;border-radius:12px;background:#00a86b;color:#fff;font:600 15px system-ui;padding:0 14px;min-height:44px;cursor:pointer}.jc-f button:disabled{opacity:.5}' +
    '@media (prefers-color-scheme:dark){.jc-box{background:#0f1714;color:#e8f3ee;border-color:#24362e}.jc-a{background:#15211c;border-color:#24362e}.jc-a a{color:#2fd08f}.jc-note{color:#9fb8ad;border-color:#24362e}.jc-chips button{background:#15211c;color:#e8f3ee;border-color:#24362e}.jc-f input{background:#0f1714;color:#e8f3ee;border-color:#24362e}}';
  var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; }
  var btn = el('button', 'jc-btn', 'AI 咨询'); btn.type = 'button'; btn.setAttribute('aria-expanded', 'false');
  var box = el('section', 'jc-box'); box.hidden = true; box.setAttribute('aria-label', 'AI 咨询管家');
  var hd = el('div', 'jc-hd'); hd.appendChild(el('b', '', 'AI 咨询管家')); var x = el('button', 'jc-x', '×'); x.type = 'button'; x.setAttribute('aria-label', '关闭'); hd.appendChild(x);
  var note = el('div', 'jc-note', 'AI 回答由 Anthropic 的 Claude 生成，只提供日本药品和就医流程的一般信息，不诊断、不报价、不给剂量，也不处理购买或寄送。请不要输入姓名、联系方式或病历。本站不保存对话内容。');
  var log = el('div', 'jc-log'); log.setAttribute('aria-live', 'polite');
  var form = el('form', 'jc-f'); var inp = el('input'); inp.placeholder = '例如：甲钴胺和弥可保是一个药吗？'; inp.maxLength = 300; inp.setAttribute('aria-label', '输入问题'); var send = el('button', '', '发送'); send.type = 'submit'; form.appendChild(inp); form.appendChild(send);
  box.appendChild(hd); box.appendChild(note); box.appendChild(log); box.appendChild(form);
  function mount() { document.body.appendChild(btn); document.body.appendChild(box); }
  if (document.body) mount(); else document.addEventListener('DOMContentLoaded', mount);
  var greeted = false;
  function toggle(open) { box.hidden = !open; btn.setAttribute('aria-expanded', String(open)); if (open) { if (!greeted) { greeted = true; say('a', '您好，我可以帮您核对日本药品的日文名、英文名和中文名，介绍药品在日本批准的用途，也可以说明日本专家第二意见的流程。\n\n如果现在出现急症，请立即联系当地急救服务。'); } inp.focus(); } }
  btn.addEventListener('click', function () { toggle(box.hidden); }); x.addEventListener('click', function () { toggle(false); });
  function say(who, text, links, extra) {
    var d = el('div', 'jc-m ' + (who === 'u' ? 'jc-u' : 'jc-a') + (extra ? ' ' + extra : ''), text);
    (links || []).forEach(function (l) { if (!/^https:\/\/(www\.)?japanmedai\.com\//.test(l.url)) return; d.appendChild(document.createElement('br')); var a = el('a', '', l.t); a.href = l.url; a.target = '_blank'; a.rel = 'noopener'; d.appendChild(a); });
    log.appendChild(d); log.scrollTop = log.scrollHeight; return d;
  }
  function chips(opts, fn) { var c = el('div', 'jc-chips'); opts.forEach(function (o) { var b = el('button', '', o); b.type = 'button'; b.addEventListener('click', function () { c.remove(); fn(o); }); c.appendChild(b); }); log.appendChild(c); log.scrollTop = log.scrollHeight; }
  function askSource() {
    S.srcAsked = true; say('a', '顺便问一句：您是从哪里看到我们的？只用于统计，不记录姓名或联系方式，可以跳过。');
    chips(SRC_OPTS.concat(['跳过']), function (o) { S.source = o === '跳过' ? '不详' : o; upsert({}); say('a', '谢谢！还有其他问题可以继续问我。'); });
  }
  function offerHuman(code) {
    if (S.handed) return;
    chips(['需要人工沟通', '暂不需要'], function (o) {
      if (o !== '需要人工沟通') return;
      S.handed = true; upsert({ status: '已转人工' }); sendLog(true, code);
      say('a', '好的，已通知工作人员。请添加' + CONTACT + '，验证消息写“官网”加您问的药名或事项，我们会尽快回复。');
    });
  }
  form.addEventListener('submit', function (e) {
    e.preventDefault(); var t = inp.value.trim(); if (!t || S.busy) return; inp.value = '';
    S.busy = true; send.disabled = true; say('u', t); var wait = say('a', '正在整理回答…');
    fetch('/api/concierge', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ text: t, history: S.history.slice(-6) }) })
      .then(function (r) { return r.ok ? r.json() : { kind: 'fallback', text: 'AI 咨询暂时不可用。请通过' + CONTACT + '联系我们。' }; })
      .catch(function () { return { kind: 'fallback', text: 'AI 咨询暂时不可用。请通过' + CONTACT + '联系我们。' }; })
      .then(function (o) {
        wait.remove(); S.history.push(t);
        var cls = o.kind === 'handoff' ? (o.code === 'H-01' ? 'jc-sos' : 'jc-h') : '';
        say('a', o.text || '', o.links, cls);
        if (o.kind === 'handoff') { upsert({ detail: o.detail, type: '转人工 ' + o.code + ' ' + o.name, status: '待人工' }); if (o.code !== 'H-01') offerHuman(o.code); }
        else if (o.kind === 'drug') upsert({ detail: o.detail, type: '药品知识' });
        else if (o.kind === 'faq' || o.kind === 'no_consent') upsert({ type: /bnct/i.test(t) ? 'BNCT' : '第二意见' });
        else if (o.kind === 'unknown_drug' || o.kind === 'blocked') { upsert({ type: '药品知识' }); offerHuman('H-05'); }
        if ((o.kind === 'drug' || o.kind === 'faq') && !S.source && !S.srcAsked) askSource();
      })
      .then(function () { S.busy = false; send.disabled = false; inp.focus(); });
  });
})();
