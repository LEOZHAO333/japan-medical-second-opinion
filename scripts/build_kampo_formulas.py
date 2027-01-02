#!/usr/bin/env python3
"""日本医疗用汉方148方档案（Founder 2026-12-30：汉方单独成类目，不放进药品目录；旧 /kampo/ 页保留不覆盖）。

Sources: content/kampo-formulas/<slug>.md  (slug = tj-001 … / jp-009 …；GPT 起草、Claude 12/30–1/2 医学审核通过)
Output:
  /kampo/formulas/                 148方一览（按症状分组）
  /kampo/formulas/<slug>/          单方档案（简体）
  /kampo/zh-tw/formulas/…          繁体（台湾用语）；日文商品名、方剂日文名不转换
Also: kampo/sitemap.xml, kampo/formulas/llms.txt, root llms.txt block,
      old /kampo/NNN/ pages get a back-link block (<!--kampo-formula:…-->, kept by pillar_links.carry),
      /kampo/ gets an entry block, scripts/kampo_formula_twins.json feeds build_hant_twins.py.
Run before build_hant_twins.py:  python3 scripts/build_kampo_formulas.py [--check]
"""
import html, json, pathlib, re, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from drug_consult_module import consult_html  # noqa: E402
from build_pillars import hant, marker_sync, sync_sitemap  # noqa: E402
import pillar_links  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[1]
SITE = "https://www.japanmedai.com"
SRC = ROOT / "content/kampo-formulas"
SERIES = "日本医疗用汉方148方"
LIST = "/kampo/formulas/"
BAD = ("草稿", "待审核", "待医学", "复审", "归档说明", "编辑版", "未发布", "GEO", "SEO", "Claude", "GPT",
       "主仓", "私库", "BLOCKED", "DRAFT", "发布前须", "审核库", "Founder", "台账")
GROUPS = [
    ("cold", "感冒与发热初期"), ("cough", "咳嗽、痰与哮喘"), ("ent", "鼻、咽喉与口腔"), ("stomach", "胃痛、胃胀与恶心"),
    ("bowel", "腹泻、腹痛与肠道"), ("constipation", "便秘与痔疮"), ("liver", "肝胆与黄疸"), ("urinary", "排尿、浮肿与口渴"),
    ("women", "月经、更年期与产后"), ("mind", "失眠、情绪与神经症"), ("pain", "疼痛、关节与神经痛"), ("skin", "皮肤问题"),
    ("weak", "体力下降、贫血与病后"), ("head", "头痛、眩晕、心悸、潮热与血压相关"), ("trauma", "外伤、牙痛与外用"),
]
GNAME = dict(GROUPS)
e = lambda x: html.escape(str(x), quote=True)

# 繁体：台湾用语补充（hant_tw 之后）
KAMPO_TW = [("低鉀血癥", "低血鉀症"), ("低鉀血症", "低血鉀症"), ("適應證", "適應症"), ("提取", "萃取"), ("厚樸", "厚朴"), ("柴樸", "柴朴"),
            ("獲批", "核准"), ("批准", "核准"), ("哮喘", "氣喘"), ("溼疹", "濕疹"), ("風溼", "風濕"), ("甘油三酯", "三酸甘油酯"),
            ("非甾體抗炎藥", "非類固醇消炎藥"), ("溼", "濕"), ("瘙癢", "搔癢"), ("自制", "自製"), ("通過", "透過"), ("胃食管反流", "胃食道逆流"), ("添加微信 ", "加微信 "), ("或發郵件至 ", "或寄電子郵件至 "),
            ("不在線銷售藥品", "不在線上販售藥品"), ("發郵件諮詢 →", "寄電子郵件詢問 →"), ("查看微信諮詢方式 →", "查看微信詢問方式 →")]
KANA = r"\u3040-\u30ff"
_PROTECT = re.compile(r"「[^」]*」|（医療用）|（調剤用）|〔[^〕]*〕[^\s，。、；）」]*|[ァ-ヿ][ァ-ヿぁ-ゟ\u4e00-\u9fff・ー]*")
JP_NAMES = []  # filled in main(): Japanese formula names kept as is in Traditional pages


def tw(s):
    keep = []
    def hold(m):
        keep.append(m.group(0)); return f"\uE000{len(keep) - 1}\uE001"
    s = _PROTECT.sub(hold, s)
    for n in JP_NAMES:
        if n in s:
            s = s.replace(n, hold(re.match(".*", n, re.S)))
    s = hant(s)
    for a, b in KAMPO_TW:
        s = s.replace(a, b)
    for _ in range(2):
        s = re.sub("\uE000(\\d+)\uE001", lambda m: keep[int(m.group(1))], s)
    return s


def ld(o):
    return '<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False, separators=(",", ":")) + "</script>"


def parse(p):
    m = re.match(r"<!--json\n(.*?)\n-->\n(.*)", p.read_text(encoding="utf-8"), re.S)
    assert m, p
    return json.loads(m.group(1)), m.group(2).strip()


def gate(meta, body, p):
    blob = json.dumps(meta, ensure_ascii=False) + body
    bad = [b for b in BAD if b in blob]
    assert not bad, (p.name, "internal words", bad)
    assert not re.search(r"\d\s*克", body + json.dumps(meta["faqs"], ensure_ascii=False)), (p.name, "gram figures are not published")
    assert len(re.sub(r"[#\s|\-]", "", body)) >= 1500, (p.name, "body too short")
    assert len(meta["sources"]) >= 3 and "pmda.go.jp" in meta["sources"][0]["url"], (p.name, "sources: >=3, PMDA first")
    for s in meta["sources"]:
        assert s["url"].startswith("https://"), (p.name, s["url"])
    assert len(meta["faqs"]) >= 5 and all(len(f["a"]) >= 10 for f in meta["faqs"]), (p.name, "FAQ")
    assert meta["group"] in GNAME, (p.name, meta["group"])
    assert re.fullmatch(r"\d{4}-\d{2}-\d{2}", meta["verified"]), p.name
    for u in meta["old"] + meta["related"]:
        assert (ROOT / u.strip("/") / "index.html").is_file(), (p.name, "missing page", u)


def inline(x, T):
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", e(T(x)))


def body_html(body, T):
    out = []
    for block in re.split(r"\n\s*\n", body):
        block = block.strip()
        if not block:
            continue
        if block.startswith("### "):
            out.append("<h3>" + e(T(block[4:].strip())) + "</h3>")
        elif block.startswith("## "):
            out.append("<h2>" + e(T(block[3:].strip())) + "</h2>")
        elif block.startswith("|") and "\n|---" in block:
            rows = [r.strip().strip("|").split("|") for r in block.split("\n") if not re.match(r"^\|[-| :]+\|$", r.strip())]
            out.append('<div class="tableWrap"><table><thead><tr>' + "".join("<th>" + e(T(c.strip())) + "</th>" for c in rows[0]) + "</tr></thead><tbody>"
                       + "".join("<tr>" + "".join("<td>" + inline(c.strip(), T) + "</td>" for c in r) + "</tr>" for r in rows[1:]) + "</tbody></table></div>")
        elif all(l.startswith("- ") for l in block.split("\n")):
            out.append("<ul>" + "".join("<li>" + inline(l[2:].strip(), T) + "</li>" for l in block.split("\n")) + "</ul>")
        else:
            out.append("<p>" + "<br>".join(inline(x, T) for x in block.split("\n")) + "</p>")
    return "".join(out)


def first_para(body):
    for p in re.split(r"\n\s*\n", body):
        p = p.strip()
        if p and not p.startswith(("#", "|", "- ")):
            return p.replace("\n", "")
    return ""


def h1_of(u):
    m = re.search(r"<h1[^>]*>(.*?)</h1>", (ROOT / u.strip("/") / "index.html").read_text(encoding="utf-8"), re.S)
    return html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip() if m else u


class L:
    """Language settings: cn (simplified) / tw (Traditional twin)."""
    def __init__(self, lang):
        self.lang = lang
        self.T = (lambda s: s) if lang == "cn" else tw
        self.base = "/kampo/formulas/" if lang == "cn" else "/kampo/zh-tw/formulas/"
        self.htmllang = "zh-CN" if lang == "cn" else "zh-Hant"

    def link(self, u):
        if self.lang == "cn":
            return u
        if u.startswith("/kampo/formulas/"):
            return "/kampo/zh-tw/formulas/" + u[len("/kampo/formulas/"):]
        if re.fullmatch(r"/kampo/\d{3}/", u) and (ROOT / "kampo/zh-tw" / u[7:10] / "index.html").is_file():
            return "/kampo/zh-tw/" + u[7:]
        if re.fullmatch(r"/guide/\d{3}/", u) and (ROOT / "zh-hant" / u.strip("/") / "index.html").is_file():
            return "/zh-hant" + u
        return {"/kampo/": "/kampo/zh-tw/", "/kampo/qa/": "/zh-hant/kampo-qa/", "/kampo/guide/": "/zh-hant/kampo-guide/"}.get(u, u)


CSS = ('<style>.article{max-width:900px;margin:0 auto;padding:36px 20px 70px;overflow-wrap:break-word}.guide p,.guide li{line-height:1.9}.guide h2{margin-top:2em}'
       '.guide .meta{color:#5b6b7a;font-size:14px}.guide .faq h3{margin-top:1.2em}.guide .tableWrap{overflow-x:auto}.guide table{border-collapse:collapse;width:100%;font-size:15px}'
       '.guide th,.guide td{border:1px solid #d6e2ea;padding:8px;text-align:left;vertical-align:top}.guide th{background:#f4f8fb}.kinfo td:first-child{white-space:nowrap;color:#456;width:8em}'
       '.klist{columns:2;column-gap:28px}.klist li{break-inside:avoid;margin:6px 0}@media(max-width:640px){.klist{columns:1}}.toc a{display:inline-block;margin:4px 8px 4px 0;padding:4px 10px;border:1px solid #dbe7f2;border-radius:999px;text-decoration:none;font-size:14px}</style>')


def shell(Lg, url, alt_cn, alt_tw, title, desc, crumb, inner, lds):
    T = Lg.T
    h = ['<!doctype html><html lang="' + Lg.htmllang + '"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">',
         f'<title>{e(title)}</title><meta name="description" content="{e(desc)}"><meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large">',
         f'<link rel="canonical" href="{SITE}{url}"><link rel="alternate" hreflang="zh-CN" href="{SITE}{alt_cn}"><link rel="alternate" hreflang="zh-TW" href="{SITE}{alt_tw}"><link rel="alternate" hreflang="x-default" href="{SITE}{alt_cn}">',
         f'<meta property="og:type" content="article"><meta property="og:site_name" content="JapanMed AI"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{SITE}{url}">'
         + ('<meta property="og:locale" content="zh_TW">' if Lg.lang == "tw" else "") + '<meta name="twitter:card" content="summary">',
         '<link rel="stylesheet" href="/assets/jmai.css">', CSS, "".join(ld(x) for x in lds), '</head><body>',
         '<div class="top"><div class="wrap nav navHome"><a class="brand" href="' + ("/" if Lg.lang == "cn" else "/zh-hant/") + '">JapanMed AI<small>' + e(T("日本医疗知识与预约协调服务平台")) + '</small></a><nav class="navMenu">'
         + f'<a href="{Lg.link("/kampo/")}">{e(T("日本汉方"))}</a><a href="{Lg.base}">{e(T("148方一览"))}</a><a href="{Lg.link("/kampo/qa/")}">{e(T("汉方100问"))}</a></nav></div></div>',
         '<main class="article guide"><div class="crumb">' + " › ".join(f'<a href="{u}">{e(t)}</a>' if u else e(t) for u, t in crumb) + '</div>',
         f'<p class="langSwitch small"><a href="{alt_tw if Lg.lang == "cn" else alt_cn}">{"繁體中文" if Lg.lang == "cn" else "简体中文"}</a></p>',
         inner, '</main><footer class="footer"><div class="wrap"><span class="footerBrand">JapanMed AI · ' + e(T("文腾株式会社")) + ' Bunto Co., Ltd.</span><br>'
         + e(T("医学信息用于教育，不替代医生诊断和治疗。")) + '</div></footer><script src="/assets/jmai-analytics.js"></script></body></html>\n']
    return "".join(h)


def render(meta, body, Lg, items):
    T, slug = Lg.T, meta["slug"]
    url, cn_url, tw_url = Lg.base + slug + "/", f"{LIST}{slug}/", f"/kampo/zh-tw/formulas/{slug}/"
    title = T(meta["title"])
    desc = T(first_para(body))[:150]
    g = meta["group"]
    rows = [("日文方剂名", meta["jp"], True), ("中文名", meta["cn"], False), ("生产销售方", meta["maker"], False)]
    if meta["code"]:
        rows.append(("识别编号", meta["code"], True))
    info = "".join(f'<tr><td>{e(T(k))}</td><td>{e(v) if keep else e(T(v))}</td></tr>' for k, v, keep in rows)
    info += f'<tr><td>{e(T("按症状分类"))}</td><td><a href="{Lg.base}#{g}">{e(T(GNAME[g]))}</a></td></tr>'
    old = meta["old"] + meta["related"]
    if old:
        info += f'<tr><td>{e(T("本站相关专题"))}</td><td>' + "<br>".join(f'<a href="{Lg.link(u)}">{e(T(h1_of(u)))}</a>' for u in old) + "</td></tr>"
    sib = [m for m in items if m["group"] == g and m["slug"] != slug]
    inner = (f'<article><header><span class="kicker">{e(T(SERIES))}</span><h1>{e(title)}</h1>'
             f'<p class="meta">{e(T("德川在東京｜JapanMed AI编辑部｜官网发布："))}{meta["published"]}{e(T("｜资料核对："))}{meta["verified"]}</p></header>'
             f'<div class="tableWrap"><table class="kinfo"><tbody>{info}</tbody></table></div>'
             + body_html(body, T)
             + f'<section class="faq"><h2>{e(T("常见问题"))}</h2>' + "".join(f'<h3>{e(T(f["q"]))}</h3><p>{inline(f["a"], T)}</p>' for f in meta["faqs"]) + "</section>"
             + f'<section class="evidencePanel"><h2>{e(T("参考资料"))}</h2><ul>' + "".join(f'<li><a href="{e(s["url"])}" target="_blank" rel="noopener">{e(T(s["label"]))}</a></li>' for s in meta["sources"])
             + f'</ul><p>{e(T("资料核对日期："))}{meta["verified"]}{e(T("。日本医疗用汉方的效能、组成、禁忌与警示以该产品最新版电子说明书为准。"))}</p></section>'
             + T(consult_html("kampo", slug))
             + f'<section class="decisionPath"><h2>{e(T("同类症状的其他汉方"))}</h2><div class="relatedGrid">'
             + "".join(f'<a href="{Lg.base}{m["slug"]}/">{nm(m, T)} →</a>' for m in sib[:10])
             + f'<a href="{Lg.base}">{e(T("日本医疗用汉方148方一览"))} →</a><a href="{Lg.link("/kampo/qa/")}">{e(T("日本汉方100问"))} →</a></div></section>'
             + f'<p class="small">{e(T("本文为JapanMed AI原创医学科普，依据日本PMDA电子说明书及公开资料整理；只提供药品信息，不替代医生诊断、处方或药师指导，不提供个人用量建议。"))}</p></article>')
    drug = {"@type": "Drug", "name": meta["jp"], "alternateName": T(meta["cn"]), "manufacturer": {"@type": "Organization", "name": T(meta["maker"])}}
    lds = [{"@context": "https://schema.org", "@type": "MedicalWebPage", "headline": title, "description": desc, "url": SITE + url, "inLanguage": Lg.htmllang,
            "datePublished": meta["published"], "dateModified": meta["verified"] if meta["verified"] > meta["published"] else meta["published"], "lastReviewed": meta["verified"],
            "about": drug, "author": {"@type": "Organization", "name": "德川在東京｜文腾株式会社" if Lg.lang == "cn" else "德川在東京｜文騰株式會社"},
            "publisher": {"@type": "Organization", "name": "JapanMed AI｜Bunto Co., Ltd.", "url": SITE + "/"},
            "isPartOf": {"@type": "CollectionPage", "name": T(SERIES), "url": SITE + Lg.base}, "citation": [s["url"] for s in meta["sources"]]},
           {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
               {"@type": "ListItem", "position": 1, "name": T("日本汉方"), "item": SITE + Lg.link("/kampo/")},
               {"@type": "ListItem", "position": 2, "name": T(SERIES), "item": SITE + Lg.base},
               {"@type": "ListItem", "position": 3, "name": title, "item": SITE + url}]},
           {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
               {"@type": "Question", "name": T(f["q"]), "acceptedAnswer": {"@type": "Answer", "text": T(f["a"]).replace("**", "")}} for f in meta["faqs"]]}]
    crumb = [(Lg.link("/kampo/"), T("日本汉方")), (Lg.base, T(SERIES)), ("", T(meta["cn"]))]
    return shell(Lg, url, cn_url, tw_url, title + T("｜日本汉方148方｜JapanMed AI"), desc, crumb, inner, lds)


def render_index(items, Lg):
    T = Lg.T
    title = T("日本医疗用汉方148方一览：按症状查津村等医疗用汉方的适应证、成分与风险")
    desc = T("日本医保收载的148个医疗用汉方方剂（津村129款及其他厂家19款），按感冒、咳嗽、胃肠、便秘、排尿、女性、失眠、疼痛、皮肤等症状分类。每方一篇档案，依据日本PMDA电子说明书整理批准适应证、生药组成、禁忌与重大不良反应，附常见问题和官方来源。")
    toc = "".join(f'<a href="#{k}">{e(T(n))}（{sum(m["group"] == k for m in items)}）</a>' for k, n in GROUPS)
    secs = ""
    for k, n in GROUPS:
        li = "".join(f'<li><a href="{Lg.base}{m["slug"]}/">{nm(m, T)}</a><br><span class="small">{e(T(m["title"]))}</span></li>'
                     for m in items if m["group"] == k)
        secs += f'<section class="panel" id="{k}"><h2>{e(T(n))}</h2><ul class="klist">{li}</ul></section>'
    intro = T("日本的医疗用汉方是按固定处方工业化生产的提取制剂，在医院和诊所由医生开具。本栏目为148个医保收载方剂各建一篇档案：津村产品按津村编号整理，其他厂家产品注明具体厂家。"
              "同名方剂不同厂家的组成和规格可能不同，使用前请以具体产品的电子说明书和医生、药师的判断为准。")
    tips = T("查找方法：先按症状分类浏览；知道方剂名称的，可在本页用浏览器查找功能搜索中文名或日文名（例如：当归芍药散、当帰芍薬散）。本站另有汉方专题文章和汉方100问，回答具体使用问题。")
    inner = (f'<article><header><span class="kicker">KAMPO 148</span><h1>{e(title)}</h1><p class="lead">{e(intro)}</p><p class="small">{e(tips)}</p></header>'
             f'<nav class="toc">{toc}</nav>{secs}'
             f'<section class="panel"><h2>{e(T("相关入口"))}</h2><ul><li><a href="{Lg.link("/kampo/")}">{e(T("日本汉方专题"))}</a></li><li><a href="{Lg.link("/kampo/qa/")}">{e(T("日本汉方100问"))}</a></li>'
             f'<li><a href="{Lg.link("/kampo/guide/")}">{e(T("日本汉方阅读指南"))}</a></li></ul>'
             f'<p class="small">{e(T("本栏目只提供药品信息，不在线销售药品，也不标示价格或个人用量。"))}</p></section></article>')
    lds = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": title, "description": desc, "url": SITE + Lg.base, "inLanguage": Lg.htmllang,
            "hasPart": [{"@type": "MedicalWebPage", "name": T(m["title"]), "url": f'{SITE}{Lg.base}{m["slug"]}/'} for m in items]}]
    crumb = [(Lg.link("/kampo/"), T("日本汉方")), ("", T(SERIES))]
    return shell(Lg, Lg.base, LIST, "/kampo/zh-tw/formulas/", title + "｜JapanMed AI", desc, crumb, inner, lds)


def nm(m, T):
    c = T(m["cn"])
    return e(c) if c == m["jp"] else f'{e(c)}（{e(m["jp"])}）'


def backlink_block(old_url, metas):
    li = "".join(f'<li><a href="{LIST}{m["slug"]}/">{e(m["cn"])}完整档案：适应证、组成与风险</a></li>' for m in metas)
    return (f'<section class="evidencePanel kampoFormula"><h2>本文提到的汉方：完整档案</h2><ul>{li}</ul>'
            f'<p class="small"><a href="{LIST}">日本医疗用汉方148方一览 →</a></p></section>')


def main():
    check = "--check" in sys.argv
    metas, bodies = [], {}
    for p in sorted(SRC.glob("*.md")):
        m, b = parse(p)
        assert m["slug"] == p.stem, p
        gate(m, b, p)
        metas.append(m); bodies[m["slug"]] = b
    assert len(metas) == 148, len(metas)
    JP_NAMES[:] = sorted({m["jp"] for m in metas if m["jp"] != m["cn"]}, key=len, reverse=True)
    order = {k: i for i, (k, _) in enumerate(GROUPS)}
    items = sorted(metas, key=lambda m: (order[m["group"]], m["id"][:2] != "TJ", m["id"]))
    out = {}
    for lg in ("cn", "tw"):
        Lg = L(lg)
        out[Lg.base.strip("/") + "/index.html"] = render_index(items, Lg)
        for m in metas:
            out[f'{Lg.base.strip("/")}/{m["slug"]}/index.html'] = render(m, bodies[m["slug"]], Lg, items)
    # old /kampo/NNN/ pages: back-link block (kept across rebuilds by pillar_links.carry)
    refs = {}
    for m in metas:
        for u in m["old"] + m["related"]:
            if re.fullmatch(r"/kampo/\d{3}/", u):
                refs.setdefault(u, []).append(m)
    edits = {}
    def anchor_before_footer_modules(t, full):
        for a in ('<section class="evidencePanel drugConsult">', "</article>", "</main>"):
            i = t.find(a)
            if i > 0:
                return t[:i] + full + t[i:]
        raise ValueError("no anchor")
    for u, ms in sorted(refs.items()):
        rel = u.strip("/") + "/index.html"
        edits[rel] = marker_sync((ROOT / rel).read_text(encoding="utf-8"), "kampo-formula", backlink_block(u, ms), anchor_before_footer_modules)
    # /kampo/ entry block
    entry = ('<section class="section kampoFormulaEntry"><div class="wrap"><span class="kicker">KAMPO 148</span><h2>日本医疗用汉方148方档案</h2>'
             '<p>日本医保收载的148个医疗用汉方，每方一篇档案：适应证、生药组成、禁忌与重大不良反应，按感冒、胃肠、便秘、排尿、女性、失眠、疼痛、皮肤等症状分类查找。</p>'
             f'<div class="priorityLinks"><a href="{LIST}">148方一览</a>' + "".join(f'<a href="{LIST}#{k2}">{n}</a>' for k2, n in GROUPS[:8]) + '</div></div></section>')
    k = (ROOT / "kampo/index.html").read_text(encoding="utf-8")
    def after_header(t, full):
        i = t.find('<section class="section hubQa">')
        assert i > 0, "kampo/index.html: no hubQa anchor"
        return t[:i] + full + t[i:]
    edits["kampo/index.html"] = marker_sync(k, "kampo-formula", entry, after_header)
    # sitemap
    sm = (ROOT / "kampo/sitemap.xml").read_text(encoding="utf-8")
    for lg in ("cn", "tw"):
        base = L(lg).base
        sm = sync_sitemap(sm, base, "2027-01-02")
        for m in metas:
            sm = sync_sitemap(sm, f'{base}{m["slug"]}/', "2027-01-02")
    edits["kampo/sitemap.xml"] = sm
    # llms
    lines = [f"# {SERIES}档案（简体 / 繁體）", "", "> 日本医保收载的医疗用汉方，每方一篇：批准适应证、组成、禁忌、重大不良反应、常见问题与官方来源。医学信息仅供教育，不代替诊断或处方。", "",
             f"- [148方一览]({SITE}{LIST})", f"- [繁體：148方一覽]({SITE}/kampo/zh-tw/formulas/)", ""]
    for k2, n in GROUPS:
        lines.append(f"## {n}")
        lines += [f'- [{m["cn"]}（{m["jp"]}）：{m["title"]}]({SITE}{LIST}{m["slug"]}/)' for m in items if m["group"] == k2]
        lines.append("")
    out["kampo/formulas/llms.txt"] = "\n".join(lines)
    root = (ROOT / "llms.txt").read_text(encoding="utf-8")
    blk = f"\n- 日本医疗用汉方148方档案 / Japanese prescription Kampo, 148 formulas: {SITE}{LIST} ｜ 繁體: {SITE}/kampo/zh-tw/formulas/ ｜ AI index: {SITE}{LIST}llms.txt\n"
    def before_kampo(t, full):
        i = t.find(f"{SITE}/kampo/")
        j = t.rfind("\n", 0, i) if i > 0 else len(t) - 1
        return t[:j] + full.rstrip("\n") + t[j:]
    edits["llms.txt"] = marker_sync(root, "kampo-formulas", blk, before_kampo)
    twins = {LIST: "/kampo/zh-tw/formulas/", **{f'{LIST}{m["slug"]}/': f'/kampo/zh-tw/formulas/{m["slug"]}/' for m in metas}}
    out["scripts/kampo_formula_twins.json"] = json.dumps(twins, ensure_ascii=False, indent=0) + "\n"
    out.update(edits)
    stale = []
    for rel, txt in out.items():
        p = ROOT / rel
        if rel.endswith(".html") and rel.startswith("kampo/") and "formulas/" in rel:
            txt = pillar_links.carry(p, txt)
        if check:
            if not p.is_file() or p.read_text(encoding="utf-8") != txt:
                stale.append(rel)
        else:
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(txt, encoding="utf-8")
    if check:
        if stale:
            sys.exit("Out of date: " + ", ".join(stale[:8]) + (f" (+{len(stale) - 8})" if len(stale) > 8 else ""))
        print(f"PASS: {len(metas)} kampo formula profiles ×2 languages, list pages, {len(refs)} old-page back-links, sitemap, llms up to date")
        return
    print(f"Built {len(metas)}×2 formula pages + 2 lists; back-links on {len(refs)} old pages")


if __name__ == "__main__":
    main()
