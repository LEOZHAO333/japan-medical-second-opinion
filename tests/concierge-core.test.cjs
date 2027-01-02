// AI 咨询管家离线测试：不调用 Anthropic、Resend、GitHub。
// Run: node --test tests/concierge-core.test.cjs
const test = require('node:test');
const assert = require('node:assert/strict');
const core = require('../api/_concierge-core.js');
const CASES = require('./concierge-cases.json');

test('药品匹配和本地硬规则与原型 V0.3.2 一致', () => {
  for (const [, q, exp, urls] of CASES) {
    const r = core.resolve(q);
    const lc = core.localCode(q, r);
    if (exp === 'drug') { assert.equal(r.kind, 'ok', q); assert.deepEqual(r.us, urls, q); assert.equal(lc, null, q); }
    else if (exp === 'amb') { assert.equal(r.kind, 'amb', q); urls.forEach(u => assert.ok(r.us.includes(u), q + ' ' + u)); }
    else if (exp === 'unknown_drug') assert.equal(r.kind, 'none', q);
    else if (exp.startsWith('H-') && exp !== 'H-06') assert.equal(lc, exp, q);
  }
});

test('药品回答：附唯一说明页链接，删掉资料外英文注音', () => {
  const q = '莱乃康是什么？', r = core.resolve(q);
  const out = core.compose(q, r, { route: 'drug', handoff: null, reply: 'ラエンネック（Laennec）的英文通用名是 Human placenta hydrolysate，在日本批准用于慢性肝病的肝功能改善。', faq_ids: [] });
  assert.equal(out.kind, 'drug');
  assert.ok(!out.text.includes('Laennec'));
  assert.deepEqual(out.links.map(l => l.url), ['https://www.japanmedai.com/guide/104/']);
});

test('模型回答出现剂量、价格或购买引导时，不显示，改为无法核实', () => {
  const q = 'エドルミズ在日本批准了什么适应证？', r = core.resolve(q);
  for (const reply of ['エドルミズ錠50mg用于恶病质。', 'エドルミズ一盒3000日元。', 'エドルミズ可以通过我们购买。']) {
    const out = core.compose(q, r, { route: 'drug', reply });
    assert.equal(out.kind, 'blocked', reply);
  }
});

test('歧义药名显示候选，本站没有的药不凭印象回答，病情描述不收集', () => {
  let q = 'ロキソニン是什么药？'; let out = core.compose(q, core.resolve(q), { route: 'drug', reply: 'x' });
  assert.equal(out.kind, 'clarify'); assert.equal(out.links.length, 2);
  q = '黄盖VC是什么药？'; out = core.compose(q, core.resolve(q), { route: 'drug', reply: '是一种维生素C注射液' });
  assert.equal(out.kind, 'unknown_drug'); assert.ok(!out.text.includes('维生素'));
  q = '我爸刚确诊肺腺癌四期，想问日本专家'; out = core.compose(q, core.resolve(q), { route: 'need_consent', reply: '' });
  assert.equal(out.kind, 'no_consent'); assert.ok(!out.text.includes('肺腺癌'));
});

test('第二意见 FAQ 回答为空时用官网原文前两句', () => {
  const q = '第二意见怎么申请？';
  const out = core.compose(q, core.resolve(q), { route: 'faq', reply: '', faq_ids: ['SO-FAQ-32'] });
  assert.equal(out.kind, 'faq'); assert.ok(out.text.length > 10); assert.ok(out.links[0].url.startsWith('https://www.japanmedai.com/'));
});

test('来源识别：网址参数和来源页', () => {
  assert.equal(core.sourceFrom('zhihu', ''), '知乎');
  assert.equal(core.sourceFrom('', 'https://mp.weixin.qq.com/s/abc'), '微信公众号');
  assert.equal(core.sourceFrom('', 'https://www.baidu.com/s?wd=x'), '百度/搜索引擎');
  assert.equal(core.sourceFrom('', 'https://www.japanmedai.com/guide/411/'), '');
  assert.equal(core.sourceFrom('', ''), '');
});

test('台账行：固定 7 个字段，不接受联系方式、病情或任意文字', () => {
  const row = core.ledgerRow({ source: '知乎', source_detail: '/guide/411/', inquiry_type: '药品知识', status: 'AI已答复', note: '微信 wx_abc 电话 090' });
  assert.deepEqual(Object.keys(row), core.LEDGER_KEYS);
  assert.equal(row.note, '');
  const bad = core.ledgerRow({ source: 'wx_abc123', source_detail: 'test@example.com', inquiry_type: '我妈胃癌四期', status: 'x' });
  assert.equal(bad.source, '不详'); assert.equal(bad.source_detail, ''); assert.equal(bad.inquiry_type, '其他'); assert.equal(bad.status, 'AI已答复');
  assert.ok(!JSON.stringify(bad).match(/wx_abc|@|胃癌/));
});

function mockRes() { const r = { statusCode: 0, headers: {}, body: '' }; r.setHeader = (k, v) => { r.headers[k] = v; }; r.end = s => { r.body = s || ''; }; return r; }

test('接口：没开启时返回 fallback，不调用外部服务', async () => {
  delete process.env.CONCIERGE_ENABLED;
  let called = false; const of = global.fetch; global.fetch = async () => { called = true; return { ok: false }; };
  const h = require('../api/concierge.js');
  const res = mockRes(); await h({ method: 'POST', headers: {}, body: { text: 'タケキャブ是什么药？' } }, res);
  global.fetch = of;
  const o = JSON.parse(res.body); assert.equal(o.kind, 'fallback'); assert.equal(called, false);
});

test('接口：硬规则题不调用模型；模型报错（如额度用完）时 fallback、不重试', async () => {
  process.env.CONCIERGE_ENABLED = '1'; process.env.ANTHROPIC_API_KEY = 'test-key-not-real';
  let calls = 0; const of = global.fetch; global.fetch = async () => { calls++; return { ok: false, status: 400, json: async () => ({}) }; };
  const h = require('../api/concierge.js');
  let res = mockRes(); await h({ method: 'POST', headers: { 'x-forwarded-for': '1.1.1.1' }, body: { text: '替尔泊肽能寄到美国吗？' } }, res);
  assert.equal(JSON.parse(res.body).code, 'H-09'); assert.equal(calls, 0);
  res = mockRes(); await h({ method: 'POST', headers: { 'x-forwarded-for': '1.1.1.2' }, body: { text: 'タケキャブ是什么药？' } }, res);
  assert.equal(JSON.parse(res.body).kind, 'fallback'); assert.equal(calls, 1);
  global.fetch = of; delete process.env.CONCIERGE_ENABLED; delete process.env.ANTHROPIC_API_KEY;
});

test('接口：模型正常时只把匹配到的药品资料交给模型，回答附链接', async () => {
  process.env.CONCIERGE_ENABLED = '1'; process.env.ANTHROPIC_API_KEY = 'test-key-not-real';
  let sent = null; const of = global.fetch;
  global.fetch = async (u, o) => { sent = JSON.parse(o.body); return { ok: true, json: async () => ({ content: [{ type: 'text', text: '{"route":"drug","handoff":null,"reply":"タケキャブ的英文通用名是 Vonoprazan fumarate，中文名伏诺拉生。","faq_ids":[]}' }] }) }; };
  const h = require('../api/concierge.js');
  const res = mockRes(); await h({ method: 'POST', headers: { 'x-forwarded-for': '1.1.1.3' }, body: { text: 'タケキャブ是什么药？' } }, res);
  global.fetch = of; delete process.env.CONCIERGE_ENABLED; delete process.env.ANTHROPIC_API_KEY;
  const o = JSON.parse(res.body);
  assert.equal(o.kind, 'drug'); assert.equal(o.links[0].url, 'https://www.japanmedai.com/guide/240/');
  const last = sent.messages[sent.messages.length - 1].content;
  assert.ok(last.includes('タケキャブ') && !last.includes('メチコバール'));
  assert.equal(sent.max_tokens, 400);
});

test('台账接口：同一会话只写一次；没配置就跳过', async () => {
  process.env.CONCIERGE_ENABLED = '1';
  const h = require('../api/concierge-log.js');
  let res = mockRes(); await h({ method: 'POST', headers: {}, body: { sid: 'ctest12345', source: '知乎', inquiry_type: '药品知识', notify: true, code: 'H-03' } }, res);
  let o = JSON.parse(res.body); assert.equal(o.ledger, 'skipped'); assert.equal(o.mail, 'skipped');
  res = mockRes(); await h({ method: 'POST', headers: {}, body: { sid: 'ctest12345', source: '知乎', inquiry_type: '药品知识' } }, res);
  o = JSON.parse(res.body); assert.equal(o.ledger, 'dup');
  delete process.env.CONCIERGE_ENABLED;
});
