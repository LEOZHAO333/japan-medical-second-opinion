#!/usr/bin/env python3
"""Traditional-Chinese twins for the Kampo and second-opinion sections (Founder 2026-11-30).

Run after the simplified generators: python3 scripts/build_hant_twins.py [--check]

Twins (Taiwan wording via scripts/hant_tw.py; page handling as build_hant_qa.py):
  /kampo/NNN/                  -> /kampo/zh-tw/NNN/        (kampo/sitemap.xml; listed on /kampo/zh-tw/)
  /kampo/qa/                   -> /zh-hant/kampo-qa/
  /second-opinion/             -> /zh-hant/second-opinion/
  /second-opinion/topics/      -> /zh-hant/second-opinion-topics/
  /second-opinion/topics/<s>/  -> /zh-hant/second-opinion-topics/<s>/

Every pair gets reciprocal hreflang (the simplified generators keep it via pillar_links.carry).
Links inside a twin point to the Traditional twin where one exists, otherwise to the simplified page.
Also syncs the sitemaps, a list on /kampo/zh-tw/ and /zh-hant/, and a block in llms.txt.
Pages marked noindex are not twinned.
"""
import pathlib, re, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import json  # noqa: E402
import pillar_links  # noqa: E402
from build_pillars import hant, sync_sitemap, marker_sync, SITE  # noqa: E402  (hant = scripts/hant_tw.py)

ROOT = pathlib.Path(__file__).resolve().parents[1]
LASTMOD = "2026-11-30"
def indexable(rel):
    p = ROOT / rel
    if not p.is_file():
        return False
    m = re.search(r'<meta name="robots" content="([^"]*)"', p.read_text(encoding="utf-8"))
    return not (m and "noindex" in m.group(1))


def pages():
    out = []  # (simplified path, traditional path, sitemap file)
    for d in sorted((ROOT / "kampo").iterdir()):
        if re.fullmatch(r"\d{3}", d.name) and indexable(f"kampo/{d.name}/index.html"):
            out.append((f"/kampo/{d.name}/", f"/kampo/zh-tw/{d.name}/", "kampo/sitemap.xml"))
    # 2026-12-28 Leo：繁体汉方首页与简体首页、内容页显示一致 -> 由简体首页转换（台湾向文章与官方查证入口另行插入）
    out.append(("/kampo/", "/kampo/zh-tw/", "kampo/sitemap.xml"))
    out.append(("/kampo/qa/", "/zh-hant/kampo-qa/", "sitemap.xml"))
    out.append(("/second-opinion/", "/zh-hant/second-opinion/", "sitemap.xml"))
    out.append(("/second-opinion/topics/", "/zh-hant/second-opinion-topics/", "sitemap.xml"))
    for d in sorted((ROOT / "second-opinion" / "topics").iterdir()):
        if d.is_dir() and indexable(f"second-opinion/topics/{d.name}/index.html"):
            out.append((f"/second-opinion/topics/{d.name}/", f"/zh-hant/second-opinion-topics/{d.name}/", "sitemap.xml"))
    # 药品说明页（Leo 2026-12-27：繁体版药品页）。名单来自 scripts/hubs/build_chronic.py 生成的 drug_pages.json
    dp = ROOT / "scripts/hubs/drug_pages.json"
    if dp.exists():
        for u in sorted(json.loads(dp.read_text(encoding="utf-8"))):
            if re.fullmatch(r"/guide/\d{3}/", u) and indexable(u.strip("/") + "/index.html"):
                out.append((u, "/zh-hant" + u, "sitemap.xml"))
    return out


# twins made by other generators
BASE_TWIN = {"/medicines/drug-names/": "/zh-hant/drug-names/", "/chronic/": "/zh-hant/chronic/",
             "/medicines/japan-specific/": "/zh-hant/japan-specific-medicines/", "/medicines/japan-pediatric/": "/zh-hant/japan-pediatric-medicines/",
             "/global/": "/zh-hant/global/",
             "/": "/zh-hant/", "/bnct/guide/": "/zh-hant/bnct-guide/", "/second-opinion/guide/": "/zh-hant/second-opinion-guide/",
             "/kampo/guide/": "/zh-hant/kampo-guide/", "/ips/guide/": "/zh-hant/ips-guide/", "/bnct/qa/": "/zh-hant/bnct-qa/",
             "/checkup/qa/": "/zh-hant/checkup-qa/", "/ips/qa/": "/zh-hant/ips-qa/", "/kampo/": "/kampo/zh-tw/"}


def hreflang(s, t):
    return (pillar_links.HSTART + f'<link rel="alternate" hreflang="zh-CN" href="{SITE}{s}">'
            f'<link rel="alternate" hreflang="zh-TW" href="{SITE}{t}">'
            f'<link rel="alternate" hreflang="x-default" href="{SITE}{s}">' + pillar_links.HEND)


CONSULT_TW = [("添加微信 ", "加微信 "), ("或發郵件至 ", "或寄電子郵件至 "), ("不在線銷售藥品", "不在線上販售藥品"),
              ("發郵件諮詢 →", "寄電子郵件詢問 →"), ("查看微信諮詢方式 →", "查看微信詢問方式 →")]


DRUG_TW = [("獲批", "核准"), ("批准", "核准"), ("原研藥", "原廠藥"), ("原研", "原廠研發"), ("通用名", "學名"),
           ("特應性皮炎", "異位性皮膚炎"), ("哮喘", "氣喘"), ("甘油三酯", "三酸甘油酯"), ("胃食管反流", "胃食道逆流"),
           ("溼疹", "濕疹"), ("風溼", "風濕"), ("保溼", "保濕"), ("降糖藥", "降血糖藥"), ("非激素", "非類固醇"),
           ("片劑", "錠劑"), ("滴眼液", "眼藥水"), ("質子泵抑制劑", "氫離子幫浦阻斷劑"), ("他汀類", "史他汀類"), ("血糖儀", "血糖機"), ("網上", "網路上"),
           ("鈣通道阻滯劑", "鈣離子通道阻斷劑"), ("阻滯劑", "阻斷劑")]


def convert(src, s, t, twin):
    h = hant(src)
    # 用药咨询模块（scripts/drug_consult_module.py）的台湾用语；只替换该模块的固定句子
    for a, b in CONSULT_TW:
        h = h.replace(a, b)
    if t.startswith("/zh-hant/guide/"):  # 药品说明页：台湾药品用语（与药名对照表繁体版一致）
        for a_, b_ in DRUG_TW:
            h = h.replace(a_, b_)
    h = re.sub(r'<html lang="[^"]*"', '<html lang="zh-Hant"', h, count=1)
    h = h.replace(f'<link rel="canonical" href="{SITE}{s}">', f'<link rel="canonical" href="{SITE}{t}">')
    h = h.replace(f'content="{SITE}{s}"', f'content="{SITE}{t}"')  # og:url
    h = re.sub(r'<meta property="og:locale" content="[^"]*">', "", h)
    h = h.replace("</title>", '</title><meta property="og:locale" content="zh_TW">', 1)
    h = re.sub(r'"inLanguage": ?"zh-CN"', '"inLanguage":"zh-Hant"', h)
    h = re.sub(r'("@id"|"url"|"item"|"mainEntityOfPage"): ?"' + re.escape(SITE + s) + r'(#[^"]*)?"',
               lambda m: m.group(1) + ':"' + SITE + t + (m.group(2) or "") + '"', h)
    h = re.sub(r'href="(/[^"#?]*)([#?][^"]*)?"', lambda m: f'href="{twin.get(m.group(1), m.group(1))}{m.group(2) or ""}"', h)
    h = pillar_links.insert_head(h, hreflang(s, t))
    note = ('<p class="small" style="max-width:860px;margin:8px auto;padding:0 16px">本頁為簡體版自動轉換的繁體中文版；'
            '頁內連結的文章若無繁體版，會開啟簡體中文。<a href="' + s + '">简体中文版</a></p>')
    h = re.sub(r"(<main[^>]*>)", lambda m: m.group(1) + note, h, count=1) if "<main" in h else re.sub(r"(<body[^>]*>)", lambda m: m.group(1) + note, h, count=1)
    # keep the back-link block build_pillars wrote on the twin (Kampo twins sit in the /kampo/zh-tw/ pillar group)
    if t.startswith("/kampo/zh-tw/"):  # build_pillars owns the back-link here; keep its block
        return pillar_links.carry(ROOT / t.strip("/") / "index.html", h)
    return h


def title_of(html_):
    m = re.search(r"<title>(.*?)</title>", html_, re.S)
    return re.sub(r"｜\s*JapanMed ?AI\s*$", "", m.group(1)).strip() if m else ""


def main():
    check = "--check" in sys.argv
    stale, edits = [], {}
    plist = pages()
    twin = dict(BASE_TWIN)
    kf = ROOT / "scripts/kampo_formula_twins.json"  # Kampo 148 profiles (scripts/build_kampo_formulas.py)
    if kf.exists():
        twin.update(json.loads(kf.read_text(encoding="utf-8")))
    twin.update({s: t for s, t, _ in plist})

    def edit(rel, fn):
        edits[rel] = fn(edits.get(rel, (ROOT / rel).read_text(encoding="utf-8")))

    kampo_items = []
    for s, t, sm in plist:
        src_rel = s.strip("/") + "/index.html"
        edit(src_rel, lambda x, s=s, t=t: pillar_links.insert_head(x, hreflang(s, t)))
        out = convert(edits[src_rel], s, t, twin)
        bad = [w for w in ("程式", "釋出", "區域性", "影象", "型別", "專案", "稽核") if w in out]
        assert not bad, (t, bad)
        edits[t.strip("/") + "/index.html"] = out
        edit(sm, lambda x, t=t: sync_sitemap(x, t, "2026-12-27" if t.startswith("/zh-hant/guide/") else LASTMOD))
        if t.startswith("/kampo/zh-tw/") and t != "/kampo/zh-tw/":
            kampo_items.append((t, title_of(out)))

    n_kampo = len(kampo_items)
    n_so = sum(1 for _, t, _ in plist if t.startswith("/zh-hant/second-opinion-topics/") and t.count("/") == 4)
    n_drug = sum(1 for _, t, _ in plist if t.startswith("/zh-hant/guide/"))
    # list on the hand-written /kampo/zh-tw/ hub
    tw_only = [(f"/kampo/zh-tw/{d.name}/", title_of((d / "index.html").read_text(encoding="utf-8")))
               for d in sorted((ROOT / "kampo/zh-tw").iterdir())
               if re.fullmatch(r"\d{3}", d.name) and not (ROOT / "kampo" / d.name / "index.html").exists()]
    li = lambda rows: "".join(f'<li><a href="{t}">{n}</a></li>' for t, n in rows)
    klist = ('<section class="section"><div class="wrap"><span class="kicker">TAIWAN</span><h2>臺灣讀者專文</h2><ul>' + li(tw_only)
             + '</ul><h2>官方查證入口</h2><ul><li><a href="https://www.pmda.go.jp/PmdaSearch/iyakuSearch/">日本PMDA醫療用醫藥品檢索</a></li>'
             '<li><a href="https://www.mhlw.go.jp/">日本厚生勞動省</a></li><li><a href="https://www.fda.gov.tw/">臺灣食品藥物管理署</a></li></ul>'
             '</div></section>')

    def before_ofc(x, full):
        i = x.find('<footer class="footer">')
        return x[:i] + full + x[i:]
    edit("kampo/zh-tw/index.html", lambda x: marker_sync(x, "hant-twins", klist, before_ofc))
    # links on /zh-hant/
    zlinks = ('<section class="guide pillarLinks"><div class="wrap"><h2>繁體中文專欄</h2><ul>'
              f'<li><a href="/zh-hant/second-opinion/">日本專家第二意見</a></li>'
              f'<li><a href="/zh-hant/second-opinion-topics/">第二意見專題文章（{n_so}篇）</a></li>'
              f'<li><a href="/kampo/zh-tw/">日本漢方知識庫（{n_kampo}篇文章）</a></li>'
              f'<li><a href="/zh-hant/kampo-qa/">日本漢方100問</a></li>'
              f'<li><a href="/zh-hant/drug-names/">日本藥品說明（{n_drug}篇）</a></li></ul></div></section>')

    def zh_anchor(x, full):
        i = x.find("<footer")
        return x[:i] + full + x[i:]
    edit("zh-hant/index.html", lambda x: marker_sync(x, "hant-twins", zlinks, zh_anchor))
    llms = (f"\n## 繁體中文專欄（自動轉換版，{LASTMOD}）\n\n"
            f"- 日本專家第二意見：{SITE}/zh-hant/second-opinion/（简体：{SITE}/second-opinion/）\n"
            f"- 第二意見專題文章（{n_so}篇）：{SITE}/zh-hant/second-opinion-topics/（简体：{SITE}/second-opinion/topics/）\n"
            f"- 日本漢方文章（{n_kampo}篇，/kampo/zh-tw/NNN/ 對應 /kampo/NNN/）：{SITE}/kampo/zh-tw/\n"
            f"- 日本漢方100問：{SITE}/zh-hant/kampo-qa/（简体：{SITE}/kampo/qa/）\n"
            f"- 日本藥品說明頁（{n_drug}篇，/zh-hant/guide/NNN/ 對應 /guide/NNN/）：索引 {SITE}/zh-hant/drug-names/\n")
    edit("llms.txt", lambda x: marker_sync(x, "hant-twins", llms, lambda tt, full: tt.rstrip("\n") + "\n\n" + full + "\n"))

    for rel, new in edits.items():
        p = ROOT / rel
        if not p.is_file() or p.read_text(encoding="utf-8") != new:
            if check:
                stale.append(rel)
            else:
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(new, encoding="utf-8")
    if check:
        if stale:
            sys.exit(f"Out of date ({len(stale)}): " + ", ".join(stale[:8]) + " … run python3 scripts/build_hant_twins.py")
        print(f"PASS: Traditional twins up to date — Kampo {n_kampo}, second-opinion topics {n_so}, drug pages {n_drug}, + 3 hubs")
    else:
        print(f"Built Traditional twins — Kampo {n_kampo}, second-opinion topics {n_so}, drug pages {n_drug}, + 3 hubs; files written: "
              f"{sum(1 for r in edits)}")


if __name__ == "__main__":
    main()
    # Kampo AI indexes (/kampo/llms*.txt, /kampo/zh-tw/llms*.txt) list the Traditional twins, so keep them in step
    import subprocess
    subprocess.run([sys.executable, str(ROOT / "scripts/build_kampo_llms.py")] + (["--check"] if "--check" in sys.argv else []),
                   check=True)
