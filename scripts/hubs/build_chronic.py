# -*- coding: utf-8 -*-
import json, html, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
R0 = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + "/"
sys.path.insert(0, R0 + "scripts")
from hant_tw import to_tw
from chronic_data import GROUPS, QUEUE, DRUGS_EXTRA
import chronic_season as SEASON
sys.path.insert(0, R0 + "scripts"); from drug_consult_module import CONTROLLED
from drug_index_data import AREAS, DRUGS as INDEX_EXTRA
e = html.escape; U = "https://www.japanmedai.com"; D = "2026-12-26"
EXTRA_TW = [("乙肝", "B肝"), ("丙肝", "C肝"), ("阿托品", "阿托平"), ("透析瘙痒", "透析搔癢"), ("瘙痒", "搔癢"), ("体重管理", "體重管理")]
HT_FIX = [("用戶", "使用者"), ("獲批", "核准"), ("批准", "核准"), ("溼疹", "濕疹"), ("風溼", "風濕"), ("特應性皮炎", "異位性皮膚炎"),
          ("哮喘", "氣喘"), ("甘油三酯", "三酸甘油酯"), ("降糖藥", "降血糖藥"), ("胃食管反流", "胃食道逆流"), ("反流", "逆流"),
          ("脫敏", "減敏"), ("原研", "原廠研發"), ("已經發布", "已經發表"), ("通用名", "學名"), ("首先核准", "率先核准"), ("非激素", "非類固醇"), ("用激素", "用類固醇"), ("保溼", "保濕"), ("甲型、B型", "A型、B型"), ("甲型、乙型", "A型、B型"),
          ("在線銷售", "在線上販售"), ("發郵件至", "寄電子郵件至"), ("或郵件", "或電子郵件"), ("、郵件", "、電子郵件"), ("可通過", "可透過"), ("或通過", "或透過"), ("添加微信", "加微信"), ("慢病問題導航", "慢性病問題導航")]
def tw(s):
    s = to_tw(s)
    for a, b in EXTRA_TW: s = s.replace(to_tw(a), b)
    for a, b in HT_FIX: s = s.replace(a, b)
    return s

def load_D(path, start, end):
    t = open(path).read(); i = t.index(start); j = t.index(end, i)
    return eval(t[i + len(start) - 1: j + 1])
SPEC = load_D(os.path.join(os.path.dirname(os.path.abspath(__file__)), "build_hub.py"), "D=[", "]\nareas")
PEDS = load_D(os.path.join(os.path.dirname(os.path.abspath(__file__)), "build_peds_hub.py"), "D = [", "]\nAREAS")
MED = [
 ("051", "Hibsago", "Bepirovirsen", "—", "慢性乙型肝炎", "GSK"),
 ("052", "イムルリオ（Inluriyo）", "Imlunestrant", "—", "ESR1突变的HR阳性HER2阴性乳腺癌", "礼来"),
 ("053", "Rhapsido", "Remibrutinib", "—", "慢性自发性荨麻疹", "诺华"),
 ("054", "マンジャロ／ゼップバウンド", "Tirzepatide", "替尔泊肽", "2型糖尿病／肥胖症", "礼来"),
 ("055", "オニバイド（Onivyde）", "Irinotecan liposome", "纳米脂质体伊立替康", "无法切除胰腺癌（一线）", "日本Servier"),
 ("056", "ツカイザ（Tukysa）", "Tucatinib", "图卡替尼", "HER2阳性胆道癌", "辉瑞"),
 ("057", "エパデールS900", "Ethyl icosapentate", "高纯度EPA（易帕德）", "高甘油三酯血症", "持田制药"),
 ("058", "ケブザラ", "Sarilumab", "萨利鲁单抗", "风湿性多肌痛（日本申请中）", "赛诺菲"),
 ("059", "サークリサ（Sarclisa）", "Isatuximab", "伊萨妥昔单抗", "多发性骨髓瘤（皮下给药设备）", "赛诺菲"),
 ("060", "イブトロジー", "Taletrectinib", "他雷替尼", "ROS1阳性非小细胞肺癌", "日本化药"),
 ("061", "テモゾロミド錠「NK」", "Temozolomide", "替莫唑胺", "垂体癌、难治性垂体腺瘤", "日本化药"),
]
def drug_rows():
    rows = []
    for d in SPEC: rows.append((d[2], d[3], d[4], d[5], f"/guide/{d[1]}/", "日本特色药"))
    for d in PEDS: rows.append((d[2], d[3], d[4], d[5], f"/guide/{d[1]}/", "儿童药"))
    for n, jp, en, cn, use, co in MED: rows.append((cn, jp, en, use, f"/medicines/{n}/", "新药"))
    for x in DRUGS_EXTRA: rows.append(tuple(x))
    seen = set(); out = []
    for r in rows:
        if r[4] in seen: continue
        seen.add(r[4]); out.append(r)
    return sorted(out, key=lambda r: r[2].lower())

# 已有说明页的药品所属领域（药名对照表分组用）
AREA_OF = {"エドルミズ錠50mg": "抗癌与血液", "リジュセアミニ点眼液0.025%": "眼科", "コレクチム軟膏0.5%・0.25%": "皮肤", "ジクアス点眼液3%": "眼科",
           "キネダック": "糖尿病", "ツイミーグ": "糖尿病", "ロゼバラミン筋注用25mg": "罕见病", "タリージェ": "神经与精神", "レミッチ": "皮肤",
           "パルモディア": "血脂", "ジェセリ錠40mg": "抗癌与血液", "グラナテック点眼液0.4%": "眼科", "セレジスト": "罕见病", "タスフィゴ錠35mg": "抗癌与血液",
           "エザルミア": "抗癌与血液", "Hibsago": "胃肠与肝胆", "イムルリオ（Inluriyo）": "抗癌与血液", "Rhapsido": "皮肤", "マンジャロ／ゼップバウンド": "糖尿病",
           "オニバイド（Onivyde）": "抗癌与血液", "ツカイザ（Tukysa）": "抗癌与血液", "エパデールS900": "血脂", "ケブザラ": "疼痛与风湿",
           "サークリサ（Sarclisa）": "抗癌与血液", "イブトロジー": "抗癌与血液", "テモゾロミド錠「NK」": "抗癌与血液"}
# 已核实的常用别名（中国等地区的同成分商品名）。只用于查找；剂型、规格与批准范围可能不同，页面上如实注明。
ALIASES = {
    "/guide/082/": ("速福达 速福達 xofluza 巴洛沙韦", "中国上市的同成分片剂商品名为速福达（Xofluza），剂型与日本颗粒剂不同"),
    "/guide/240/": ("沃克 vocinti", "中国上市的同成分商品名为沃克（Vocinti）"),
}
def kampo_rows():
    """日本医疗用汉方148方（content/kampo-formulas，独立类目，不计入药品数）——首页查找时作为第二组结果。"""
    import glob
    out = []
    for f in sorted(glob.glob(R0 + "content/kampo-formulas/*.md")):
        m = json.loads(re.match(r"<!--json\n(.*?)\n-->", open(f).read(), re.S).group(1))
        out.append(m)
    return sorted(out, key=lambda m: (m["id"][:2] != "TJ", m["id"]))

def slug(en):
    return "d-" + re.sub(r"[^a-z0-9]+", "-", en.lower()).strip("-")[:48]
def all_rows():
    """药名对照表全部药品：已有说明页的 + drug_index_data 扩充的（无说明页，链接到对照表锚点）。"""
    rows, seen, ids = [], set(), set()
    def sid(en):
        s = slug(en); k = s; i = 2
        while k in ids: k = f"{s}-{i}"; i += 1
        ids.add(k); return k
    idx = {r[2]: r for r in INDEX_EXTRA}  # 日文商品名 -> (领域, 类别, 日文, 英文, 中文, 用途, 日本特色)
    for cn, jp, en, use, u, cat in drug_rows():
        ix = idx.get(jp)
        area = ix[0] if ix else ("儿童" if cat == "儿童药" else AREA_OF.get(jp, "其他"))
        rows.append(dict(cn=cn, jp=jp, en=en, use=use, url=u, page=True, area=area, feat=(ix[6] if ix else cat), id=sid(en)))
        seen.add(jp)
    for area, cat, jp, en, cn, use, feat in INDEX_EXTRA:
        if jp in seen: continue
        seen.add(jp); rows.append(dict(cn=cn, jp=jp, en=en, use=use, url="", page=False, area=area, feat=feat, id=sid(en)))
    return rows

CSS = '<style>main.article{max-width:1080px;margin:0 auto;padding:36px 20px 70px;box-sizing:border-box}.article p,.article li{line-height:1.85}.panel{padding:22px;border:1px solid #d7e6f2;border-radius:16px;background:#fbfdff;margin:20px 0}.tbl{overflow-x:auto}table{border-collapse:collapse;width:100%;font-size:15px}th,td{border:1px solid #dbe7f2;padding:9px;text-align:left;vertical-align:top}th{background:#f4f8fb}.toc a{display:inline-block;margin:4px 8px 4px 0;padding:4px 10px;border:1px solid #dbe7f2;border-radius:999px;text-decoration:none;font-size:14px}.drugs{font-size:14px;color:#456}.langSwitch{font-size:14px}.soon{color:#7a8a99;font-size:13px}.panel h2{margin-top:1.4em}</style>'

def shell(lang, url, alt, title, desc, crumb, body, ld):
    hl = "zh-CN" if lang == "cn" else "zh-Hant-TW"
    alts = f'<link rel="alternate" hreflang="zh-CN" href="{U}{alt["cn"]}"><link rel="alternate" hreflang="zh-TW" href="{U}{alt["ht"]}"><link rel="alternate" hreflang="x-default" href="{U}{alt["cn"]}">'
    sw = f'<a href="{alt["ht"]}">繁體中文</a>' if lang == "cn" else f'<a href="{alt["cn"]}">简体中文</a>'
    tag = "日本医疗知识与预约协调服务平台" if lang == "cn" else "日本醫療知識與預約協調服務平台"
    home = "/" if lang == "cn" else "/zh-hant/"
    foot = "医疗信息用于教育与资料整理，不替代医生诊断和治疗。" if lang == "cn" else "網站內容用於醫療資訊整理與健康教育，不替代醫師的診斷與治療。"
    scripts = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    ch = " › ".join(f'<a href="{h}">{e(n)}</a>' for h, n in crumb[:-1]) + " › " + e(crumb[-1][1])
    return (f'<!doctype html><html lang="{hl}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(title)}｜JapanMed AI</title><meta name="description" content="{e(desc)}"><meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large"><link rel="canonical" href="{U}{url}">{alts}<meta property="og:type" content="website"><meta property="og:site_name" content="JapanMed AI"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{U}{url}"><meta name="twitter:card" content="summary"><link rel="stylesheet" href="/assets/jmai.css">{CSS}{scripts}</head><body>'
            f'<div class="top"><div class="wrap nav navHome"><a class="brand" href="{home}">JapanMed AI<small>{tag}</small></a></div></div>'
            f'<main class="article"><div class="crumb">{ch}</div><p class="langSwitch">{sw}</p><article>{body}</article></main>'
            f'<footer class="footer"><div class="wrap"><span class="footerBrand">JapanMed AI · 文腾株式会社 Bunto Co., Ltd.</span><br>{foot}</div></footer><script src="/assets/jmai-analytics.js"></script></body></html>')

def season(lang, T0):
    """顶部季节模块（内容见 chronic_season.py）。"""
    S = SEASON
    def T(s):
        s = T0(s)
        if lang != "cn":
            for a, b in S.HT: s = s.replace(a, b)
        return s
    def L2(u): return L(lang, u) if lang != "cn" else u
    h = f'<section class="panel season" id="{S.KEY}"><h2>{e(T(S.H2))}</h2><p><b>{e(T(S.LEAD))}</b></p>'
    for sub, items in S.BLOCKS:
        h += f'<h3>{e(T(sub))}</h3>'
        for it in items:
            if isinstance(it, tuple):
                _, hd, rows = it
                h += '<div class="tbl"><table><thead><tr>' + "".join(f'<th>{e(T(x))}</th>' for x in hd) + '</tr></thead><tbody>'
                h += "".join('<tr>' + "".join(f'<td>{e(T(c))}</td>' for c in r) + '</tr>' for r in rows) + '</tbody></table></div>'
            else:
                h += f'<p>{e(T(it))}</p>'
    h += f'<h3>{e(T("常见问题"))}</h3>' + "".join(f'<h4>{e(T(q))}</h4><p>{e(T(a))}</p>' for q, a in S.FAQ)
    h += f'<h3>{e(T("延伸阅读"))}</h3><ul>' + "".join(f'<li><a href="{L2(u)}">{e(T(n))}</a></li>' for u, n in S.READ) + '</ul>'
    h += f'<h3>{e(T("资料来源"))}</h3><ul class="drugs">' + "".join(f'<li><a href="{u}" rel="noopener">{e(T(n))}</a></li>' for n, u in S.SOURCES) + '</ul>'
    h += f'<p class="drugs">{e(T("资料核对：" + S.REVIEWED + "。JapanMed AI 编辑部。本节为公共健康教育，不提供个人诊断、处方或药品交易。"))}</p></section>'
    faq = [{"@type": "Question", "name": T(q), "acceptedAnswer": {"@type": "Answer", "text": T(a)}} for q, a in S.FAQ]
    return h, faq

def chronic(lang):
    T = (lambda s: s) if lang == "cn" else tw
    url = "/chronic/" if lang == "cn" else "/zh-hant/chronic/"
    alt = {"cn": "/chronic/", "ht": "/zh-hant/chronic/"}
    title = T("慢病问题导航：糖尿病、血脂、乙肝、肾病、胃病、过敏、眼病、神经痛等常见问题与日本药品")
    desc = T("按海外华人最常搜索的慢病问题整理：糖尿病、血脂异常、乙肝与肝病、慢性肾病与透析、胃病与便秘、过敏与湿疹、干眼青光眼与近视、神经痛与神经疾病、关节风湿、体重管理、更年期和儿童慢病。每个问题都链接到日本诊疗与药品说明页，附日文商品名、英文通用名和中文名对照。")
    toc = f'<a href="#{SEASON.KEY}"><b>{e(T(SEASON.NAV))}</b></a>' + "".join(f'<a href="#{g["key"]}">{e(T(g["name"]))}</a>' for g in GROUPS)
    secs, faq = season(lang, T)
    for g in GROUPS:
        qs = "".join(f'<li><a href="{u}">{e(T(q))}</a></li>' for q, u in g["qs"])
        drugs = "；".join(f'{jp}（{en}，{T(cn)}）' for jp, en, cn in g["drugs"])
        dl = f'<p class="drugs">{e(T("相关日本药品名称："))}{e(drugs)}</p>' if drugs else ""
        secs += f'<section class="panel" id="{g["key"]}"><h2>{e(T(g["name"]))}</h2><p>{e(T(g["intro"]))}</p><h3>{e(T("常见问题"))}</h3><ul>{qs}</ul>{dl}</section>'
        if not drugs: continue
        faq.append({"@type": "Question", "name": T(f"{g['name']}方面，日本有哪些相关药品？"), "acceptedAnswer": {"@type": "Answer", "text": T(f"本站整理的{g['name']}相关日本药品包括：") + drugs + T("。药品是否适合，需要由医生根据诊断判断。")}})
    lead = T("这一页按“用户真正会怎么问”来整理慢病问题。每个问题都对应一篇已经发布的说明页，介绍的是日本的批准状态、日本说明书和公开证据，不构成用药建议。药名统一用日文商品名加英文通用名，方便您在日本医院、药局或搜索时核对。")
    tail = f'<section class="panel"><h2>{e(T("找不到您的问题？"))}</h2><p>{e(T("可以查看"))}<a href="/medicines/drug-names/" >{e(T("日本药品名称对照表"))}</a>{e(T("，或按地区查看"))}<a href="/global/">{e(T("全球华人健康导航"))}</a>{e(T("。对日本用药有疑问，或需要日本专家意见时，可通过"))}<a href="/second-opinion/">{e(T("日本专家第二意见"))}</a>{e(T("、微信 Japanyao111 或邮件 wenteng33333@gmail.com 咨询。本站不提供药品价格、代购或邮寄服务。"))}</p></section>'
    body = f'<header><span class="kicker">CHRONIC CONDITIONS</span><h1>{e(title)}</h1><p class="lead">{e(lead)}</p></header><nav class="toc">{toc}</nav>{secs}{tail}'
    ld = [{"@context": "https://schema.org", "@type": "MedicalWebPage", "name": title, "description": desc, "url": U + url, "inLanguage": "zh-CN" if lang == "cn" else "zh-Hant", "datePublished": D, "dateModified": SEASON.REVIEWED, "lastReviewed": SEASON.REVIEWED, "publisher": {"@type": "Organization", "name": "JapanMed AI｜Bunto Co., Ltd.", "url": U + "/"}},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": faq}]
    crumb = [("/" if lang == "cn" else "/zh-hant/", T("首页")), (url, T("慢病问题导航"))]
    return url, shell(lang, url, alt, title, desc, crumb, body, ld)

def L(lang, u):
    """Traditional pages link to the /zh-hant/guide/NNN/ twin of a drug page (built by scripts/build_hant_twins.py)."""
    return "/zh-hant" + u if lang == "ht" and re.fullmatch(r"/guide/\d{3}/", u or "") else u

DN_JS = ("<style>.dnsearch{margin:14px 0;padding:12px 14px;border:1px solid #d7e6f2;border-radius:12px;background:#fbfdff}.dnsearch input{padding:8px 10px;border:1px solid #c7d7ea;border-radius:8px;font-size:16px;width:min(100%,360px)}#dncount{color:#5b6b7a;font-size:14px}</style>"
         "<script>(function(){function go(){var q=document.getElementById('dnq');if(!q)return;var rows=document.querySelectorAll('tr[data-k]'),c=document.getElementById('dncount'),no=document.getElementById('dnnone');"
         "q.addEventListener('input',function(){var v=q.value.trim().toLowerCase().replace(/\\s+/g,''),n=0;rows.forEach(function(r){var s=!v||r.getAttribute('data-k').indexOf(v)>-1;r.hidden=!s;if(s)n++});"
         "document.querySelectorAll('h2.dnarea').forEach(function(h){var tb=h.nextElementSibling,vis=tb&&tb.querySelector('tr[data-k]:not([hidden])');h.hidden=!vis;if(tb)tb.hidden=!vis});"
         "c.textContent=v?n+' / '+rows.length:'';no.hidden=!(v&&n===0)})}if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go()})();</script>")

def names(lang):
    T = (lambda s: s) if lang == "cn" else tw
    url = "/medicines/drug-names/" if lang == "cn" else "/zh-hant/drug-names/"
    alt = {"cn": "/medicines/drug-names/", "ht": "/zh-hant/drug-names/"}
    rows = all_rows(); n_page = sum(r["page"] for r in rows)
    title = T(f"日本药品名称对照表：{len(rows)}款日本药品的日文商品名、英文通用名、中文名与用途")
    desc = T(f"{len(rows)}款日本常用、具有日本特色的药品名称对照：慢病原研药、靶向药与新特药、在日本已批准的跨国药企热销药、日本药店药与益生菌、儿童药，按疾病领域分组，列出日文商品名、英文通用名、中文名、用途和日本特色（日本原研、日本全球首批等）。其中{n_page}款附详细说明页。")
    cols = [T(x) for x in ["日文商品名", "英文通用名", "中文名", "用途", "日本特色", "说明页"]]
    areas = [a for a in AREAS if any(r["area"] == a for r in rows)] + sorted({r["area"] for r in rows} - set(AREAS))
    toc = "".join(f'<a href="#a{i}">{e(T(a))}（{sum(r["area"] == a for r in rows)}）</a>' for i, a in enumerate(areas))
    secs = ""
    for i, a in enumerate(areas):
        tr = ""
        for r in sorted((r for r in rows if r["area"] == a), key=lambda r: (not r["page"], r["en"].lower())):
            name = f'<a href="{L(lang, r["url"])}"><b>{e(r["jp"])}</b></a>' if r["page"] else f'<b>{e(r["jp"])}</b>'
            cnh = e(T(r["cn"])) + ("" if lang == "ht" or r["cn"] == "—" else "<br><small>" + e(tw(r["cn"])) + "</small>")
            al = ALIASES.get(r["url"])
            if al: cnh += "<br><small>" + e(T(al[1])) + "</small>"
            dk = " ".join(dict.fromkeys([r["jp"], r["en"], r["cn"], tw(r["cn"]), r["use"], tw(r["use"]), al[0] if al else ""])).lower().replace(" ", "")
            det = f'<a href="{L(lang, r["url"])}">{e(T("查看"))} →</a>' if r["page"] else f'<span class="soon">{e(T("整理中"))}</span>'
            tr += f'<tr id="{r["id"]}" data-k="{e(dk)}"><td>{name}</td><td>{e(r["en"])}</td><td>{cnh}</td><td>{e(T(r["use"]))}</td><td>{e(T(r["feat"]))}</td><td>{det}</td></tr>'
        secs += f'<h2 id="a{i}" class="dnarea">{e(T(a))}</h2><div class="tbl"><table><thead><tr>' + "".join(f"<th>{c}</th>" for c in cols) + f'</tr></thead><tbody>{tr}</tbody></table></div>'
    lead = T("同一种药在日本、中国和欧美往往名字不同，中文译名也常常不统一。这张表按疾病领域整理日本常用、具有日本特色的药品，以及在日本已经批准的跨国药企热销药：日文商品名、英文通用名和中文名一一对照，并注明日本原研或日本全球首批等特点。表中每一款药都有详细说明页，点击日文商品名即可查看；可以用下面的搜索框按日文名、英文通用名或中文名查找。日本医疗用汉方另见“日本医疗用汉方148方一览”。")
    body = (f'<header><span class="kicker">DRUG NAME INDEX</span><h1>{e(title)}</h1><p class="lead">{e(lead)}</p></header>'
            + f'<p class="kampoTip"><b>{e(T("日本医疗用汉方另设专区："))}</b><a href="{"/kampo/formulas/" if lang == "cn" else "/kampo/zh-tw/formulas/"}">{e(T("148方一览（按症状查找，每方一篇）"))} →</a></p>'
            + f'<div class="dnsearch" role="search"><label for="dnq">{e(T("查找药品："))}</label><input id="dnq" type="search" placeholder="{e(T("例如：タケキャブ、Vonoprazan、伏诺拉生、沃克"))}" autocomplete="off"> <span id="dncount" aria-live="polite"></span>'
              f'<p id="dnnone" hidden>{e(T("没有找到。可以换成日文名或英文通用名再试；汉方药请查看"))}<a href="{"/kampo/formulas/" if lang == "cn" else "/kampo/zh-tw/formulas/"}">{e(T("日本医疗用汉方148方一览"))}</a>{e(T("。"))}</p></div>'
              + DN_JS +
            f'<nav class="toc">{toc}</nav><section class="panel">{secs}'
            f'<p><small>{e(T("中文名仅为常见译名，以各国药监部门的正式名称为准。“—”表示尚无统一中文译名。“日本特色”一栏只写可以核实的原研企业或日本首批信息。注射剂、抗癌药和医院专用药须在医疗机构由医生使用。"))}</small></p></section>'
            f'<section class="panel"><h2>{e(T("对药品还有疑问？"))}</h2><p>{e(T("不同国家和地区的批准情况、处方规则和入境携带规定都不一样。想进一步了解某款药在日本的使用情况，可以添加微信 Japanyao111 或发邮件至 wenteng33333@gmail.com，简单说明所在国家或地区和想了解的公开资料。初次联系不需要提供诊断、病历或身份证件。抗癌药和注射剂需要在医疗机构使用，如果正在考虑到日本治疗，可以先了解"))}<a href="/second-opinion/">{e(T("日本专家二次会诊"))}</a>{e(T("。本站只提供药品信息，不在线销售药品，也不标示价格。"))}</p></section>'
            f'<section class="panel"><h2>{e(T("相关导航"))}</h2><ul><li><a href="/chronic/">{e(T("慢病问题导航"))}</a></li><li><a href="/medicines/japan-specific/">{e(T("日本特色药一览"))}</a></li><li><a href="/medicines/japan-pediatric/">{e(T("日本儿童常用药30款"))}</a></li><li><a href="{"/kampo/formulas/" if lang == "cn" else "/kampo/zh-tw/formulas/"}">{e(T("日本医疗用汉方148方一览"))}</a></li><li><a href="/kampo/080/">{e(T("日本医生最常开的50种汉方"))}</a></li><li><a href="/medicines/036/">{e(T("同一成分有多个商品名，怎么确认是不是同一种药？"))}</a></li></ul></section>')
    items = [{"@type": "ListItem", "position": i + 1, "url": (U + L(lang, r["url"])) if r["page"] else f'{U}{url}#{r["id"]}', "item": {"@type": "Drug", "name": r["jp"], "nonProprietaryName": r["en"], "alternateName": [x for x in dict.fromkeys([r["cn"], tw(r["cn"])]) if x and x != "—"], "url": (U + L(lang, r["url"])) if r["page"] else f'{U}{url}#{r["id"]}'}} for i, r in enumerate(rows)]
    ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": title, "description": desc, "url": U + url, "inLanguage": "zh-CN" if lang == "cn" else "zh-Hant", "datePublished": D, "dateModified": D, "mainEntity": {"@type": "ItemList", "numberOfItems": len(rows), "itemListElement": items}}]
    crumb = [("/" if lang == "cn" else "/zh-hant/", T("首页")), ("/medicines/" if lang == "cn" else "/zh-hant/japan-specific-medicines/", T("日本新药与新疗法") if lang == "cn" else "日本特色藥"), (url, T("日本药品名称对照表"))]
    return url, shell(lang, url, alt, title, desc, crumb, body, ld), len(rows)

for lang in ["cn", "ht"]:
    for fn in (chronic, names):
        r = fn(lang); url, page = r[0], r[1]
        p = R0 + url.lstrip("/") + "index.html"; os.makedirs(os.path.dirname(p), exist_ok=True); open(p, "w").write(page)
N = len(all_rows())

# homepage "查日本药品" lookup (2026-12-26 定位调整：药品信息为首页第一入口)
HS, HE = "<!--home-drug:start-->", "<!--home-drug:end-->"
def home_block(lang):
    T = (lambda s: s) if lang == "cn" else tw
    P = {"cn": ("/medicines/drug-names/", "/chronic/", "/medicines/japan-specific/", "/medicines/japan-pediatric/"),
         "ht": ("/zh-hant/drug-names/", "/zh-hant/chronic/", "/zh-hant/japan-specific-medicines/", "/zh-hant/japan-pediatric-medicines/")}[lang]
    lis = ""; shown = 0
    for r in all_rows():
        if r["url"] in CONTROLLED: continue  # 受控药品不在首页推荐
        shown += 1
        cn, jp, en, use = r["cn"], r["jp"], r["en"], r["use"]
        u = L(lang, r["url"]) if r["page"] else P[0] + "#" + r["id"]
        al = ALIASES.get(r["url"])
        k = " ".join(dict.fromkeys([jp, en, cn, tw(cn), use, tw(use), al[0] if al else ""])).lower()
        sub = en + ("" if cn == "—" else " · " + T(cn))
        lis += (f'<li data-k="{e(k)}"><a href="{u}" data-jmai-track="home_drug" data-jmai-id="home_drug_{re.sub(r"[^A-Za-z0-9]+", "_", u).strip("_")}" data-jmai-position="home">'
                f'<b>{e(jp)}</b><span>{e(sub)}</span></a></li>')
    kb = "/kampo/formulas/" if lang == "cn" else "/kampo/zh-tw/formulas/"
    kl = "".join(f'<li data-k="{e(" ".join(dict.fromkeys([m["cn"], tw(m["cn"]), m["jp"], m["id"].lower()])).lower())}" hidden><a href="{kb}{m["slug"]}/" data-jmai-track="home_kampo" data-jmai-id="home_kampo_{m["slug"].replace("-", "_")}" data-jmai-position="home">'
                 f'<b>{e(T(m["cn"]))}</b><span>{e(m["jp"])} · {e(T("日本医疗用汉方"))}</span></a></li>' for m in kampo_rows())
    js = ("<script>(function(){var q=document.getElementById('drugq'),l=document.getElementById('druglist'),n=document.getElementById('drugnone');if(!q||!l)return;"
          "var it=l.children,kl=document.getElementById('kampolist'),kh=document.getElementById('kampohd'),kt=kl?kl.children:[];"
          "q.addEventListener('input',function(){var v=q.value.trim().toLowerCase(),c=0,k=0;for(var i=0;i<it.length;i++){var s=!v||it[i].getAttribute('data-k').indexOf(v)>-1;"
          "it[i].hidden=!s;if(s)c++}var kw=/^(汉方|漢方|kampo|かんぽう)$/.test(v);for(var j=0;j<kt.length;j++){var ks=!!v&&(kw||kt[j].getAttribute('data-k').indexOf(v)>-1)&&k<8;kt[j].hidden=!ks;if(ks)k++}"
          "if(kh)kh.hidden=!(v&&(k>0||kw));n.hidden=c>0||k>0||kw})})();</script>")
    return (HS + f'<div class="drugbox" id="drug-lookup" role="search" aria-labelledby="drug-title"><div class="sheethd"><h2 id="drug-title">{T("查日本药品")}</h2><span class="count">{shown} {T("款")}</span></div>'
            f'<div class="dq"><label for="drugq">{T("输入日文名、英文通用名或中文名")}</label><input id="drugq" type="search" placeholder="{e(T("例如：マンジャロ、Tirzepatide、替尔泊肽"))}" autocomplete="off"></div>'
            f'<ul class="druglist" id="druglist">{lis}</ul><div id="kampohd" hidden><p class="dnone"><b>{e(T("日本汉方"))}</b> · <a href="{kb}">{e(T("148方一览"))} →</a></p><ul class="druglist" id="kampolist">{kl}</ul></div>'
            f'<p class="dnone" id="drugnone" hidden>{e(T("没有找到。可以换成日文名或英文通用名再试，或查看完整药名对照表；汉方药请查看日本医疗用汉方148方一览。"))}</p>'
            f'<p class="drugchips"><a href="{P[1]}">{T("慢病问题导航")}</a><a href="{P[2]}">{T("日本特色药")}</a><a href="{P[3]}">{T("儿童常用药30款")}</a><a href="/kampo/080/">{T("常用汉方50种")}</a></p>'
            f'<div class="sheetft"><p>{e(T("本站只提供药品信息，不在线销售药品，也不标示价格。"))}</p><a class="btn small" href="{P[0]}">{T("完整药名对照表")}</a></div></div>' + js + HE)
for lang, hp in (("cn", "index.html"), ("ht", "zh-hant/index.html")):
    t0 = open(R0 + hp).read(); blk = home_block(lang)
    if HS in t0: t1 = re.sub(re.escape(HS) + ".*?" + re.escape(HE), lambda _: blk, t0, count=1, flags=re.S)
    else:
        assert "<!--home-drug-anchor-->" in t0, hp; t1 = t0.replace("<!--home-drug-anchor-->", blk, 1)
    open(R0 + hp, "w").write(t1)

# llms block: user phrasing -> page, plus drug aliases (GEO entity matching)
lines = ["- 慢病问题导航 / Chronic conditions hub: " + U + "/chronic/ ｜ 繁體: " + U + "/zh-hant/chronic/",
         f"- 日本药品名称对照表 / Japanese drug name index（{N}款）: " + U + "/medicines/drug-names/ ｜ 繁體: " + U + "/zh-hant/drug-names/"]
for g in GROUPS:
    lines.append(f"- {g['name']} / {g['en']}: " + "；".join(f"{q} → {U}{u}" for q, u in g["qs"]))
CONTROLLED = {"Nalfurafine hydrochloride": "（中国按第二类精神药品管理）", "Diazepam": "（管制精神药品）"}
# llms block 2: every drug page as one entity line (JP brand / English generic / Chinese name -> page)
PR = [r for r in all_rows() if r["page"]]
AR = [a for a in AREAS if any(r["area"] == a for r in PR)] + sorted({r["area"] for r in PR} - set(AREAS))
pl = []
for a in AR:
    pl.append(f"### {a}")
    for r in sorted((r for r in PR if r["area"] == a), key=lambda r: r["en"].lower()):
        cn = "" if r["cn"] in ("—", "") else r["cn"] + "（"
        name = (cn + r["jp"] + " / " + r["en"] + "）") if cn else (r["jp"] + "（" + r["en"] + "）")
        note = CONTROLLED.get(r["en"], "")
        pl.append(f"- {name}：{r['use']}{note}：{U}{r['url']}")
    pl.append("")
pblock = (f"## 日本药品说明页索引 / Japanese drug pages ({len(PR)} pages, verified 2026-12-27)\n\n"
 "One line per medicine that has a full explanation page on this site: Chinese name, Japanese brand name / English generic name, the use approved in Japan, and the page URL. Grouped by therapeutic area. Information only; no prices, purchasing, shipping or dosing guidance.\n\n"
 + "\n".join(pl).rstrip() + "\n\n")
# drug entity map for build_guides.py (schema.org Drug on each drug page)
json.dump({r["url"]: {"jp": r["jp"], "en": r["en"], "cn": r["cn"], "use": r["use"], "area": r["area"]} for r in PR},
          open(R0 + "scripts/hubs/drug_pages.json", "w"), ensure_ascii=False, indent=0, sort_keys=True)
block = ("## 慢病问题与药名关键词 / Chronic-condition questions and drug-name aliases (verified 2026-12-26)\n\n"
 "Common questions Chinese-speaking users ask about chronic conditions, each mapped to the page that answers it. Drug names are given as Japanese brand + English generic + Chinese name so the same medicine can be matched across languages. Information only; no prices, purchasing, shipping or dosing guidance.\n\n"
 + "\n".join(lines) + "\n\n")
for p in [R0 + "llms.txt", R0 + "medicines/llms.txt"]:
    t = open(p).read()
    if "## 慢病问题与药名关键词" in t:
        t = re.sub(r"## 慢病问题与药名关键词.*?\n\n(?=## |<!--)", block, t, count=1, flags=re.S)
    else:
        m = re.search(r"## 日本儿童常用药 / Japanese pediatric medicines.*?\n\n(?=## |<!--)", t, flags=re.S); assert m, p
        t = t[:m.end()] + block + t[m.end():]
    if "## 日本药品说明页索引" in t:
        t = re.sub(r"## 日本药品说明页索引.*?\n\n(?=## (?!#)|<!--)", lambda _: pblock, t, count=1, flags=re.S)
    else:
        m = re.search(r"## 慢病问题与药名关键词.*?\n\n(?=## |<!--)", t, flags=re.S); assert m, p
        t = t[:m.end()] + pblock + t[m.end():]
    open(p, "w").write(t)

# keyword map TSV (internal, for the review hub)
H = os.environ.get("REVIEW_HUB", os.path.join(R0, "..", "japanmed-ai-review-hub")) + "/docs/keyword-map/"
os.makedirs(H, exist_ok=True)
with open(H + "chronic-questions.tsv", "w") as f:
    f.write("group\tuser_question\tpage\tstatus\n")
    for g in GROUPS:
        for q, u in g["qs"]: f.write(f"{g['name']}\t{q}\t{U}{u}\tlive\n")
with open(H + "article-queue.tsv", "w") as f:
    f.write("priority\tdisease\tjp_brand\tgeneric_en\tcn_name_to_verify\tnote\tstatus\n")
    for i, q in enumerate(QUEUE): f.write(f"{i+1}\t" + "\t".join(q) + "\tqueued\n")
with open(H + "drug-name-index.tsv", "w") as f:
    f.write("area\tcn\tjp_brand\tgeneric_en\tuse\tjapan_feature\tpage\n")
    for r in all_rows(): f.write("\t".join([r["area"], r["cn"], r["jp"], r["en"], r["use"], r["feat"], (U + r["url"]) if r["page"] else "to_write"]) + "\n")
print("chronic + names built", N)
