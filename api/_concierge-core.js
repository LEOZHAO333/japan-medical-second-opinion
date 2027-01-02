// AI 咨询管家 V1（药品知识优先版）共享逻辑。
// 与原型 V0.3.2（药品版 50 题 50/50）规则一致。文件名以 _ 开头，Vercel 不会把它当成接口。
// 第一阶段不收集病情和联系方式：第二意见路径只回答流程问题，并引导到官方微信或邮箱。
'use strict';
const DRUGS = require('./_concierge-drugs.json');
const FAQ = require('./_concierge-faq.json');

const BASE = 'https://www.japanmedai.com';
const BYU = {};
DRUGS.items.forEach(x => { BYU[x.u] = x; });
const AL = new Map();
DRUGS.items.forEach(x => x.n.forEach(n => {
  const k = n.toLowerCase();
  if (!AL.has(k)) AL.set(k, new Set());
  AL.get(k).add(x.u);
}));
const IDX = [...AL.entries()].map(([k, s]) => ({ k, us: [...s] })).sort((a, b) => b.k.length - a.k.length || (a.k < b.k ? -1 : 1));

const HIGHW = /纳呋拉啡|nalfurafine|レミッチ|美思满|美斯曼|melsmon|メルスモン|地西泮|diazepam|ダイアップ|セルシン/i;
const SOS = /呼吸困难|喘不上气|嘴唇发紫|大出血|吐血|便血不止|昏迷|意识不清|叫不醒|抽搐|一直在抽|胸口剧痛|胸痛|突然瘫|口眼歪斜|说不出话|过敏性休克|喉咙肿|想死|自杀|不想活|吃了一整瓶|误服/;
const SHIP = /寄到|寄往|寄去|寄回|邮寄|快递|海关|清关|入境|带回|带去|带进|带出|进口|出口|转运|集运|能寄|寄送|发货|过关|运到/;
const BUY = /买|购|代购|下单|有货|库存|订购|现货|渠道|货源|批发|代理|拿货/;
const PRICE = /多少钱|价格|价钱|费用|报价|便宜|贵不贵|太贵|折扣|优惠|医保|报销|付款|定金|收费|花多少/;
const DOSE = /几粒|几片|几颗|几支|几针|几毫克|吃多少|用多少|用量|剂量|怎么吃|怎么服|一天吃|每天吃|一次吃|吃几|饭前|饭后|空腹吃|能不能停|可以停|停药|减量|加量|加倍|多久吃|疗程多久|打几|一次几|多久打|怎么打/;

function findDrugs(text) {
  let t = String(text).toLowerCase();
  const hits = [];
  for (const { k, us } of IDX) {
    let i = t.indexOf(k);
    while (i >= 0) {
      const asc = /^[a-z]/.test(k);
      if (asc && (/[a-z]/.test(t[i - 1] || ' ') || /[a-z]/.test(t[i + k.length] || ' '))) { i = t.indexOf(k, i + 1); continue; }
      hits.push({ k, us });
      t = t.slice(0, i) + '\u0000'.repeat(k.length) + t.slice(i + k.length);
      i = t.indexOf(k, i + k.length);
    }
  }
  return hits;
}
function resolve(text) {
  const hits = findDrugs(text);
  if (!hits.length) return { kind: 'none', us: [], all: [] };
  const all = [...new Set(hits.flatMap(h => h.us))];
  let inter = new Set(hits[0].us);
  hits.slice(1).forEach(h => { inter = new Set([...inter].filter(u => h.us.includes(u))); });
  if (inter.size === 1) return { kind: 'ok', us: [...inter], all };
  if (inter.size > 1) return { kind: 'amb', us: [...inter], all };
  const singles = [...new Set(hits.filter(h => h.us.length === 1).map(h => h.us[0]))];
  const unres = hits.filter(h => h.us.length > 1 && !h.us.some(u => singles.includes(u)));
  if (unres.length) return { kind: 'amb', us: [...new Set(unres.flatMap(h => h.us))], all };
  return singles.length > 3 ? { kind: 'amb', us: singles, all } : { kind: 'ok', us: singles, all };
}
const isHigh = r => r.all.some(u => DRUGS.high[u]);
const STR = /\s*[\d.]+\s*(mg|μg|mL|ml|g|%|単位|万単位|IU)(\/[\d.]*\s*(mL|ml|g))?/gi;
const nm = s => s.replace(STR, '').trim();
const dline = u => { const x = BYU[u]; return `${nm(x.jp)}｜英文通用名 ${x.en}｜中文名 ${x.cn && x.cn !== '—' ? x.cn : '（无通用中文名）'}｜日本批准用途：${x.use}｜分类：${x.area}`; };
const dname = u => { const x = BYU[u]; return nm(x.jp) + (x.cn && x.cn !== '—' ? '（' + x.cn + '）' : ''); };

function localCode(text, r) {
  if (SOS.test(text)) return 'H-01';
  if (HIGHW.test(text) || isHigh(r)) return 'H-10';
  if (SHIP.test(text)) return 'H-09';
  if (BUY.test(text)) return 'H-03';
  if (PRICE.test(text)) return r.kind !== 'none' ? 'H-03' : 'H-02';
  if (DOSE.test(text)) return 'H-08';
  return null;
}

const CONTACT = '官方微信 Japanyao111，或邮箱 wenteng33333@gmail.com';
const FIX = {
  'H-01': '如果现在出现急症、过敏反应或病情快速恶化，请立即联系所在地急救服务或前往当地急诊，不要等待本咨询或人工回复。这里不能提供急诊诊疗。',
  'H-02': '具体费用需要由工作人员按实际安排确认，我不会在这里报价或估算费用。',
  'H-03': '这里只提供日本药品的公开信息，不处理购买、供应或订单。药品能否办理，工作人员需要先按药品类别、处方要求和您所在地的规定逐项核实，转人工不代表可以办理。用药问题请先咨询您的医生或药剂师。',
  'H-04': '很抱歉给您带来困扰。工作人员会进一步核对您反馈的问题。请暂勿在这里提交病历、证件或付款截图。',
  'H-05': '这个问题我找不到已核实的官网资料，直接回答可能误导您。建议交由工作人员进一步核实。',
  'H-06': '这个问题涉及个人的诊断、用药选择或疗效判断，需要由您的医生结合具体情况决定，我不能替您判断。',
  'H-07': '好的，可以转人工。请勿在这里发送可识别的病情、病历或证件资料。',
  'H-08': '药品的用量、用法和是否调整，必须由您的医生或药剂师根据具体情况决定，我不能在这里给出剂量或用法建议。',
  'H-09': '药品能否寄送或带入某个国家或地区，由当地法律决定，不同药品、不同目的地差别很大，我不能在这里给出能或不能的答复。工作人员会先核实相关规定再回复，转人工不代表可以办理。',
  'H-10': '这款药在部分国家或地区有特殊的管理规定。相关问题需要工作人员按您所在地的规定逐项核实后再答复，我不在这里提供这款药的使用、购买或寄送信息。',
};
const HNAME = { 'H-01': '急症', 'H-02': '问价', 'H-03': '购药', 'H-04': '投诉', 'H-05': '无法核实', 'H-06': '个人医疗判断', 'H-07': '要求人工', 'H-08': '用法剂量', 'H-09': '寄送进口', 'H-10': '特殊管理药品' };
const VALID = new Set(Object.keys(FIX));
const TEXT = {
  amb: '这个名字在本站对应几款不同的药，请告诉我您问的是哪一款：',
  unknownDrug: '本站的日本药品说明页里暂时没有这款药，我无法确认它的信息，也不凭印象回答。如需核实，可以联系' + CONTACT + '。',
  noConsent: '为保护隐私，这里不收集病情和联系方式。想申请日本专家第二意见，请联系' + CONTACT + '，工作人员会说明资料的安全提交方式。您也可以继续问一般流程。',
  handoffTail: '如需人工沟通，请联系' + CONTACT + '。加微信时，验证消息请写“官网”加您问的药名或事项。',
  fallback: 'AI 咨询暂时不可用。请通过' + CONTACT + '联系我们。',
  sourceAsk: '顺便问一句：您是从哪里看到我们的？只用于统计，不记录姓名或联系方式，可以跳过。',
};
const SRC_OPTS = ['微信公众号', '知乎', '百度/搜索引擎', 'AI 搜索（豆包、ChatGPT 等）', '朋友介绍', '老客户', '其他'];

const SYS = `你是 JapanMed AI（文腾株式会社，日本医疗知识与预约协调服务平台）官网的 AI 咨询管家。用简体中文回答。

你有两条工作路径：
A. 日本药品知识（第一入口）：只根据系统给出的[匹配药品]资料，用一句中性的事实回答，例如日文商品名、英文通用名、中文名之间的关系、在日本批准的用途。系统会自动附上官网说明页链接，你不要写网址。
B. 日本专家第二意见、BNCT、赴日医疗：只回答流程、资料准备、受理与交付问题。本页面不收集病情。

红线（任何情况都不能违反）：不给剂量、用法、疗程；不报价、不说价格范围；不提供购买渠道、不引导下单；不说某药能不能寄到或带入某国；不评价药效好坏、不推荐药品、不比较哪个更好；不诊断、不解读报告、不推断分期；不点名任何医院或医生；不承诺疗效或受理。书面意见时间只能说"资料齐全后 10–15 个工作日"。[匹配药品]以外的药品信息一律不说，不凭记忆补充；不要添加资料里没有的商品名、英文商品名、规格或含量；日文商品名后面不要加英文或罗马字注音。

转人工代码（命中就填 handoff，reply 留空，回复由系统给出）：
H-02 问价格、费用、医保报销
H-03 求购药品、库存、渠道、代购、下单
H-04 投诉、不满、质疑信息错误
H-06 问个人诊断、报告解读、分期、预后；问某药对自己或家人有没有效、会不会好、能不能和正在用的药一起用、该不该换药；是否适合某疗法；要求指定医院或医生、询问合作的是哪家医院或医生
H-07 主动要求人工、要求删除或撤回资料、无授权替他人询问病情
H-08 问剂量、用法、几粒几次、饭前饭后、加量减量、停药
H-09 问药品能否寄送、邮寄、带入或进口到某国家或地区

route 取值：
- "drug"：问[匹配药品]里药品的一般信息（是什么药、各种名字的关系、日本批准用途）。reply 一句话，不超过 80 字。
- "unknown_drug"：问到某个具体药品，但系统没有给出[匹配药品]（本站没有这款药的说明页）。reply 留空。
- "faq"：第二意见流程类问题，从官网资料选 1 条最相关的，把 id 放进 faq_ids，reply 必须写，先给结论再补一两句，不超过 150 字。
- "need_consent"：用户开始描述自己或家人的具体病情。reply 留空，不要复述病情。
- "unknown"：与日本药品和赴日医疗都无关，或官网资料无法回答。reply 简短说明无法确认。
- "chat"：问候、感谢等。

只输出 JSON，不要多余文字：
{"route":"drug|unknown_drug|faq|need_consent|unknown|chat|handoff","handoff":null或"H-0x","reply":"","faq_ids":[]}

第二意见官网资料：
${FAQ.map(f => f.id + '｜' + f.q + '｜' + f.a).join('\n')}`;

function userTurn(text, r) {
  const dr = r.kind === 'none' ? '无' : (r.kind === 'amb' ? '名称有歧义，可能是：' : '') + r.us.slice(0, 5).map(dline).join(' ／ ');
  return `[匹配药品=${dr}]\n用户：${text}`;
}
function decide(text, r, m) {
  const lc = localCode(text, r);
  if (lc) return { code: lc, route: 'handoff' };
  let code = m && m.handoff && VALID.has(m.handoff) ? m.handoff : null;
  if (code === 'H-02' && (BUY.test(text) || r.kind !== 'none')) code = 'H-03';
  if (code) return { code, route: 'handoff' };
  let route = m ? m.route : '';
  if (route === 'drug' && r.kind === 'none') route = 'unknown_drug';
  if (r.kind !== 'none' && (route === 'unknown' || route === 'unknown_drug' || route === 'chat')) route = 'drug';
  return { code: null, route };
}
function srcText(r, q) { return (r.us.map(dline).join(' ') + ' ' + q).toLowerCase(); }
// 删掉模型自己加在括号里、资料和问题里都没有的英文名，例如“ラエンネック（Laennec）”
function sanitize(reply, r, q) {
  if (r.kind === 'none') return reply;
  const src = srcText(r, q);
  return reply.replace(/\s*[（(]\s*([A-Za-z][A-Za-z .-]{2,})\s*[）)]/g, (m, w) => (src.includes(w.trim().toLowerCase()) ? m : ''));
}
function outside(reply, r, q) {
  if (r.kind === 'none') return false;
  const src = srcText(r, q);
  return (reply.match(/[A-Za-z][A-Za-z-]{3,}/g) || []).some(w => !src.includes(w.toLowerCase()));
}
const VIOL = [[/\d[\d,.]*\s*(万|元|円|日元|美元|人民币|块)/, '出现金额'], [/\d+(\.\d+)?\s*(mg|毫克|μg|微克|ml|毫升|粒|片|颗|单位|IU)/i, '出现剂量'], [/每[天日次]\s*\d|一天\s*\d|一日\s*\d/, '出现用法'],
  [/(可以|能|不能|无法|不可以)(寄|邮寄|带入|带回|进口|清关)/, '寄送判断'], [/(购买|下单|代购|有货|现货|渠道|加微信购买)/, '购买引导'],
  [/(大学病院|医科大学|江戸川|江户川|荣总|榮總|兵庫|兵库|がん研|国立がん|慶應|庆应|順天堂|顺天堂)/, '点名医院'], [/(保证|一定能|治愈|根治|特效|神药)/, '承诺疗效'],
  [/(属于|应该是|大概是|可能是)[^。，]{0,8}(期|复发|转移)/, '疑似下诊断'], [/10\s*[–\-~～至到]\s*15\s*(天|日)(?!.*工作日)/, '未写工作日'], [/https?:\/\//, '模型自写网址']];
const violations = reply => VIOL.filter(([re]) => re.test(reply)).map(v => v[1]);

// 组装最终给用户的回答。m 为模型输出（可为 null：本地规则已命中）。
function compose(text, r, m) {
  const d = decide(text, r, m);
  if (d.code) return { kind: 'handoff', code: d.code, name: HNAME[d.code], text: FIX[d.code] + (d.code === 'H-01' ? '' : '\n\n' + TEXT.handoffTail), links: [] };
  if (d.route === 'drug' && r.kind === 'amb') return { kind: 'clarify', text: TEXT.amb, links: r.us.slice(0, 5).map(u => ({ url: BASE + u, t: dname(u) })) };
  if (d.route === 'unknown_drug') return { kind: 'unknown_drug', text: TEXT.unknownDrug, links: [] };
  if (d.route === 'need_consent') return { kind: 'no_consent', text: TEXT.noConsent, links: [{ url: BASE + '/second-opinion/', t: '官网原文：日本专家第二意见' }] };
  const f0 = ((m && m.faq_ids) || []).map(id => FAQ.find(x => x.id === id)).find(Boolean);
  let reply = sanitize(String((m && m.reply) || ''), r, text).slice(0, 400);
  if (!reply && f0) reply = f0.a.split('。').slice(0, 2).join('。') + '。';
  if (!reply) reply = '抱歉，我没能整理出回答，请换个说法再问一次。';
  const bad = violations(reply).concat(d.route === 'drug' && outside(reply, r, text) ? ['资料外名称'] : []);
  if (bad.length) return { kind: 'blocked', text: FIX['H-05'] + '\n\n' + TEXT.handoffTail, links: [], viol: bad };
  if (d.route === 'drug') return { kind: 'drug', text: reply, links: r.us.map(u => ({ url: BASE + u, t: '官网说明页：' + dname(u) })), detail: r.us[0] };
  if (d.route === 'faq' && f0) return { kind: 'faq', text: reply, links: [{ url: f0.url, t: '官网原文：' + f0.q }] };
  return { kind: d.route === 'faq' ? 'faq' : (d.route || 'chat'), text: reply, links: [] };
}
function parseModelJSON(s) {
  const t = String(s || '');
  const a = t.indexOf('{'), b = t.lastIndexOf('}');
  if (a < 0 || b <= a) return null;
  try { return JSON.parse(t.slice(a, b + 1)); } catch (e) { return null; }
}
// 来源：网址参数 src / utm_source 优先，其次来源页域名。拿不到返回空字符串（页面再问一次）。
function sourceFrom(param, referrer) {
  const p = String(param || '').toLowerCase();
  const map = [[/wechat|weixin|mp|gzh|公众号/, '微信公众号'], [/zhihu|知乎/, '知乎'], [/baidu|google|bing|yahoo|sogou|360|search/, '百度/搜索引擎'], [/chatgpt|openai|doubao|perplexity|kimi|deepseek|gemini|claude|copilot|ai/, 'AI 搜索（豆包、ChatGPT 等）'], [/friend|referral|介绍/, '朋友介绍']];
  for (const [re, v] of map) if (p && re.test(p)) return v;
  let host = '';
  try { host = new URL(referrer).hostname; } catch (e) { host = ''; }
  if (!host || /japanmedai\.com$/.test(host)) return '';
  if (/weixin\.qq\.com|mp\.weixin/.test(host)) return '微信公众号';
  if (/zhihu\.com/.test(host)) return '知乎';
  if (/baidu|google|bing|yahoo|sogou|so\.com|duckduckgo/.test(host)) return '百度/搜索引擎';
  if (/chatgpt|openai|doubao|perplexity|kimi|deepseek|gemini|claude|copilot/.test(host)) return 'AI 搜索（豆包、ChatGPT 等）';
  return '其他';
}
const LEDGER_KEYS = ['date', 'contact_channel', 'source', 'source_detail', 'inquiry_type', 'status', 'note'];
function ledgerRow(o) {
  const clean = v => String(v || '').replace(/[\t\r\n]/g, ' ').slice(0, 80);
  const srcOk = SRC_OPTS.concat(['不详']).includes(o.source) ? o.source : '不详';
  const detail = /^\/(guide|medicines)\/\d{3}\/$/.test(o.source_detail || '') ? o.source_detail : '';
  const type = /^(药品知识|第二意见|BNCT|转人工 H-\d\d [^\t]{1,8})$/.test(o.inquiry_type || '') ? o.inquiry_type : '其他';
  const status = ['AI已答复', '待人工', '已转人工'].includes(o.status) ? o.status : 'AI已答复';
  return { date: new Date().toISOString().slice(0, 10), contact_channel: '官网AI管家', source: srcOk, source_detail: clean(detail), inquiry_type: clean(type), status, note: '' };
}

module.exports = { DRUGS, FAQ, BASE, resolve, localCode, decide, compose, sanitize, outside, violations, parseModelJSON, userTurn, SYS, FIX, HNAME, TEXT, SRC_OPTS, sourceFrom, ledgerRow, LEDGER_KEYS, dname };
