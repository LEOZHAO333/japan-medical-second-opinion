#!/usr/bin/env python3
"""Traditional-Chinese twins for the Kampo and second-opinion sections (Founder 2026-11-30).

Run after the simplified generators: python3 scripts/build_hant_twins.py [--check]

Twins (OpenCC s2tw + Taiwan wording whitelist; page handling as build_hant_qa.py):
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
import pillar_links  # noqa: E402
from build_pillars import sync_sitemap, marker_sync, SITE  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[1]
LASTMOD = "2026-11-30"
# Medical text: OpenCC s2tw (characters + Taiwan variants only), then a short whitelist of Taiwan wording.
# Not s2twp: its IT phrase table turns 局部→區域性, 图像→影象, 类型→型別, 项目→專案, 文件→檔案, 对象→物件, 支持→支援.
TW_WORDS = [("信息", "資訊"), ("視頻", "影片"), ("鏈接", "連結"), ("網絡", "網路"), ("默認", "預設"), ("軟件", "軟體"),
            ("屏幕", "螢幕"), ("打印", "列印"), ("發佈", "發布"), ("酰", "醯")]
_cc = None


def hant(text):
    global _cc
    if _cc is None:
        import opencc
        _cc = opencc.OpenCC("s2tw")
    out = _cc.convert(text)
    for a, b in TW_WORDS:
        out = out.replace(a, b)
    return out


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
    out.append(("/kampo/qa/", "/zh-hant/kampo-qa/", "sitemap.xml"))
    out.append(("/second-opinion/", "/zh-hant/second-opinion/", "sitemap.xml"))
    out.append(("/second-opinion/topics/", "/zh-hant/second-opinion-topics/", "sitemap.xml"))
    for d in sorted((ROOT / "second-opinion" / "topics").iterdir()):
        if d.is_dir() and indexable(f"second-opinion/topics/{d.name}/index.html"):
            out.append((f"/second-opinion/topics/{d.name}/", f"/zh-hant/second-opinion-topics/{d.name}/", "sitemap.xml"))
    return out


# twins made by other generators
BASE_TWIN = {"/": "/zh-hant/", "/bnct/guide/": "/zh-hant/bnct-guide/", "/second-opinion/guide/": "/zh-hant/second-opinion-guide/",
             "/kampo/guide/": "/zh-hant/kampo-guide/", "/ips/guide/": "/zh-hant/ips-guide/", "/bnct/qa/": "/zh-hant/bnct-qa/",
             "/checkup/qa/": "/zh-hant/checkup-qa/", "/ips/qa/": "/zh-hant/ips-qa/", "/kampo/": "/kampo/zh-tw/"}


def hreflang(s, t):
    return (pillar_links.HSTART + f'<link rel="alternate" hreflang="zh-CN" href="{SITE}{s}">'
            f'<link rel="alternate" hreflang="zh-TW" href="{SITE}{t}">'
            f'<link rel="alternate" hreflang="x-default" href="{SITE}{s}">' + pillar_links.HEND)


def convert(src, s, t, twin):
    h = hant(src)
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
    return pillar_links.carry(ROOT / t.strip("/") / "index.html", h)


def title_of(html_):
    m = re.search(r"<title>(.*?)</title>", html_, re.S)
    return re.sub(r"｜\s*JapanMed ?AI\s*$", "", m.group(1)).strip() if m else ""


def main():
    check = "--check" in sys.argv
    stale, edits = [], {}
    plist = pages()
    twin = dict(BASE_TWIN)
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
        edit(sm, lambda x, t=t: sync_sitemap(x, t, LASTMOD))
        if t.startswith("/kampo/zh-tw/"):
            kampo_items.append((t, title_of(out)))

    n_kampo = len(kampo_items)
    n_so = sum(1 for _, t, _ in plist if t.startswith("/zh-hant/second-opinion-topics/") and t.count("/") == 4)
    # list on the hand-written /kampo/zh-tw/ hub
    klist = ('<section><h2>日本漢方文章（繁體版，共' + str(n_kampo) + '篇）</h2><ul>'
             + "".join(f'<li><a href="{t}">{n}</a></li>' for t, n in kampo_items) + "</ul></section>")

    def before_ofc(x, full):
        i = x.find("<section><h2>官方查證入口")
        return x[:i] + full + x[i:]
    edit("kampo/zh-tw/index.html", lambda x: marker_sync(x, "hant-twins", klist, before_ofc))
    # links on /zh-hant/
    zlinks = ('<section class="guide pillarLinks"><div class="wrap"><h2>繁體中文專欄</h2><ul>'
              f'<li><a href="/zh-hant/second-opinion/">日本專家第二意見</a></li>'
              f'<li><a href="/zh-hant/second-opinion-topics/">第二意見專題文章（{n_so}篇）</a></li>'
              f'<li><a href="/kampo/zh-tw/">日本漢方知識庫（{n_kampo}篇文章）</a></li>'
              f'<li><a href="/zh-hant/kampo-qa/">日本漢方100問</a></li></ul></div></section>')

    def zh_anchor(x, full):
        i = x.find("<footer")
        return x[:i] + full + x[i:]
    edit("zh-hant/index.html", lambda x: marker_sync(x, "hant-twins", zlinks, zh_anchor))
    llms = (f"\n## 繁體中文專欄（自動轉換版，{LASTMOD}）\n\n"
            f"- 日本專家第二意見：{SITE}/zh-hant/second-opinion/（简体：{SITE}/second-opinion/）\n"
            f"- 第二意見專題文章（{n_so}篇）：{SITE}/zh-hant/second-opinion-topics/（简体：{SITE}/second-opinion/topics/）\n"
            f"- 日本漢方文章（{n_kampo}篇，/kampo/zh-tw/NNN/ 對應 /kampo/NNN/）：{SITE}/kampo/zh-tw/\n"
            f"- 日本漢方100問：{SITE}/zh-hant/kampo-qa/（简体：{SITE}/kampo/qa/）\n")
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
        print(f"PASS: Traditional twins up to date — Kampo {n_kampo}, second-opinion topics {n_so}, + 3 hubs")
    else:
        print(f"Built Traditional twins — Kampo {n_kampo}, second-opinion topics {n_so}, + 3 hubs; files written: "
              f"{sum(1 for r in edits)}")


if __name__ == "__main__":
    main()
