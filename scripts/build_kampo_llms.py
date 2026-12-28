#!/usr/bin/env python3
"""Rebuild /kampo/llms.txt, /kampo/llms-full.txt and /kampo/zh-tw/llms*.txt from the published pages.

Leo 2026-12-28: the Kampo AI index must match the published content pages, like the BNCT / checkup
indexes ("由已发布网页自动生成，只含已上线内容"). So everything here is read from the built HTML:
  - the 100 questions from /kampo/qa/<theme>/index.html (question, answer, 核对要点, sources);
  - simplified articles /kampo/NNN/ and Traditional articles /kampo/zh-tw/NNN/ (title = <h1>);
  - the Traditional 100問 titles from /zh-hant/kampo-qa/.
No GitHub raw files, review notes or hand-written counts.
The "<!-- kampo-articles:start/end -->" block (written by build_kampo_articles.py) is kept verbatim.

  python3 scripts/build_kampo_llms.py          # write
  python3 scripts/build_kampo_llms.py --check  # fail if any file is out of date
"""
import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://www.japanmedai.com"
THEMES = ["concepts", "quality", "indications", "safety", "evidence"]
MS, ME = "<!-- kampo-articles:start -->", "<!-- kampo-articles:end -->"
NOTE_CN = "医学信息仅供教育，不代替诊断或处方；具体制剂的效能、组成、禁忌与警示以该产品最新版日本仿单为准。"
NOTE_TW = "醫學資訊僅供教育，不代替診斷或處方；個別製劑的效能、組成、禁忌與警示以該產品最新版日本仿單為準。"


def text(fragment):
    """HTML fragment -> plain text; relative links become absolute URLs."""
    fragment = re.sub(r'<a href="(/[^"]*)"[^>]*>.*?</a>', lambda m: SITE + m.group(1), fragment, flags=re.S)
    fragment = re.sub(r"<[^>]+>", "", fragment)
    return re.sub(r"\s+", " ", html.unescape(fragment)).strip()


def h1(path):
    m = re.search(r"<h1[^>]*>(.*?)</h1>", path.read_text(encoding="utf-8"), re.S)
    return text(m.group(1)) if m else ""


def questions():
    out = {}
    for th in THEMES:
        page = (ROOT / "kampo/qa" / th / "index.html").read_text(encoding="utf-8")
        name = text(re.search(r"<h1[^>]*>(.*?)</h1>", page, re.S).group(1))
        items = []
        for m in re.finditer(r'<article class="qa"><h2 id="(s-\d{3})">(.*?)</h2>(.*?)</article>', page, re.S):
            qid, title, body = m.group(1), text(m.group(2)), m.group(3)
            body = re.sub(r'<div class="qa-feedback".*?</div>', "", body, flags=re.S)
            parts = {}
            for p in re.findall(r"<p>(.*?)</p>", body, re.S):
                k = re.match(r"\s*<strong>(.*?)</strong>(.*)", p, re.S)
                if k:
                    key = text(k.group(1)).rstrip("：:")
                    val = k.group(2)
                    if key == "来源":
                        parts[key] = list(dict.fromkeys(re.findall(r'href="(https?://[^"]+)"', val))) or [text(val)]
                    else:
                        parts[key] = text(val)
            items.append({"id": qid, "title": title, "answer": parts.get("直接回答", ""),
                          "check": parts.get("核对要点", ""), "sources": parts.get("来源", []),
                          "url": f"{SITE}/kampo/qa/{th}/#{qid}"})
        items.sort(key=lambda x: x["id"])
        out[th] = (name, items)
    n = sum(len(v[1]) for v in out.values())
    assert n == 100, f"expected 100 Kampo questions, got {n}"
    return out


def articles(base):
    rows = []
    for d in sorted(p for p in (ROOT / base).iterdir() if p.is_dir() and re.fullmatch(r"\d{3}", p.name)):
        f = d / "index.html"
        if f.exists():
            rows.append((d.name, h1(f), f"{SITE}/{base}/{d.name}/"))
    return rows


def keep_block(path):
    t = path.read_text(encoding="utf-8") if path.exists() else ""
    m = re.search(re.escape(MS) + r".*?" + re.escape(ME), t, re.S)
    return m.group(0) if m else ""


def links_cn(qs):
    lines = [f"- [日本汉方专题]({SITE}/kampo/)", f"- [日本汉方100问]({SITE}/kampo/qa/)"]
    lines += [f"- [{qs[th][0]}（{len(qs[th][1])}题）]({SITE}/kampo/qa/{th}/)" for th in THEMES]
    lines += [f"- [汉方阅读指南]({SITE}/kampo/guide/)", f"- [繁體中文：日本漢方專題]({SITE}/kampo/zh-tw/)",
              f"- [繁體中文：日本漢方100問]({SITE}/zh-hant/kampo-qa/)", f"- [100问完整正文]({SITE}/kampo/llms-full.txt)",
              f"- [全站索引]({SITE}/llms.txt)"]
    return "\n".join(lines)


def early_cn(rows):
    early = [r for r in rows if int(r[0]) < 51]
    return f"## 日本汉方长文（/kampo/{early[0][0]}/–/kampo/{early[-1][0]}/）\n\n" + "".join(
        f"- [{t}]({u})\n" for _, t, u in early) if early else ""


def build_cn_index(qs, rows, block):
    s = ["# 日本汉方｜已发布100问与长文", "", f"> 本索引由已发布网页自动生成，只含已上线内容。{NOTE_CN}", "", links_cn(qs), ""]
    s.append("## 已发布100问\n")
    for th in THEMES:
        name, items = qs[th]
        s.append(f"### {name}（{len(items)}题）\n")
        s += [f"- [{q['title']}]({q['url']})" for q in items]
        s.append("")
    s.append(early_cn(rows).rstrip() + "\n")
    if block:
        s.append(block + "\n")
    return "\n".join(s).rstrip() + "\n"


def build_cn_full(qs, rows, block):
    s = ["# 日本汉方｜已发布100问完整正文", "", f"> 本文件由已发布网页自动生成，只含已上线内容。{NOTE_CN}", "",
         f"- 网页版：{SITE}/kampo/qa/", f"- 索引：{SITE}/kampo/llms.txt", ""]
    for th in THEMES:
        name, items = qs[th]
        s.append(f"# {name}（{len(items)}题）\n")
        for q in items:
            s.append(f"## {q['title']}\n")
            s.append(q["answer"] + "\n")
            if q["check"]:
                s.append(f"核对要点：{q['check']}\n")
            for src in q["sources"]:
                s.append(f"来源：{src}")
            s.append(f"网页：{q['url']}\n")
    s.append(early_cn(rows).rstrip() + "\n")
    if block:
        s.append(block + "\n")
    return "\n".join(s).rstrip() + "\n"


def tw_questions():
    t = (ROOT / "zh-hant/kampo-qa/index.html").read_text(encoding="utf-8")
    out = []
    for sec in re.finditer(r"<section><h2><a href=\"(/kampo/qa/[a-z]+/)\">(.*?)</a></h2><ul>(.*?)</ul></section>", t, re.S):
        items = re.findall(r'<li><a href="([^"]+)">(.*?)</a></li>', sec.group(3), re.S)
        out.append((text(sec.group(2)), [(SITE + h, text(x)) for h, x in items]))
    assert sum(len(i) for _, i in out) == 100, "expected 100 Traditional question titles"
    return out


def build_tw(rows, full, qs=None):
    tq = tw_questions()
    s = ["# 日本漢方｜已發布文章與100問（繁體中文）", "",
         f"> 本{'檔案' if full else '索引'}由已發布網頁自動產生，只含已上線內容。{NOTE_TW}", "",
         f"- [日本漢方專題（繁體）]({SITE}/kampo/zh-tw/)", f"- [日本漢方100問（繁體）]({SITE}/zh-hant/kampo-qa/)",
         f"- [簡體中文專題]({SITE}/kampo/)", f"- [100問完整正文（簡體）]({SITE}/kampo/llms-full.txt)", f"- [全站索引]({SITE}/llms.txt)", "",
         f"## 繁體中文文章（{len(rows)}篇）\n"]
    s += [f"- [{t}]({u})" for _, t, u in rows]
    s.append("")
    if not full:
        s.append("## 日本漢方100問（題目為繁體；回答頁面目前為簡體中文）\n")
        for name, items in tq:
            s.append(f"### {name}\n")
            s += [f"- [{x}]({h})" for h, x in items]
            s.append("")
        return "\n".join(s).rstrip() + "\n"
    # full: the 100 answers converted with the site's Taiwan-wording converter (scripts/hant_tw.py)
    sys.path.insert(0, str(ROOT / "scripts"))
    from hant_tw import to_tw as hant
    s.append("## 日本漢方100問完整正文（由簡體版轉換為臺灣用語；網頁版回答目前為簡體中文）\n")
    for th in THEMES:
        name, items = qs[th]
        s.append(f"### {hant(name)}（{len(items)}題）\n")
        for q in items:
            s.append(f"#### {hant(q['title'])}\n")
            s.append(hant(q["answer"]) + "\n")
            if q["check"]:
                s.append(f"核對要點：{hant(q['check'])}\n")
            for src in q["sources"]:
                s.append(f"來源：{src}")
            s.append(f"網頁：{q['url']}\n")
    return "\n".join(s).rstrip() + "\n"


def main():
    check = "--check" in sys.argv
    qs = questions()
    rows_cn = articles("kampo")
    rows_tw = articles("kampo/zh-tw")
    targets = {
        ROOT / "kampo/llms.txt": build_cn_index(qs, rows_cn, keep_block(ROOT / "kampo/llms.txt")),
        ROOT / "kampo/llms-full.txt": build_cn_full(qs, rows_cn, keep_block(ROOT / "kampo/llms-full.txt")),
        ROOT / "kampo/zh-tw/llms.txt": build_tw(rows_tw, False),
        ROOT / "kampo/zh-tw/llms-full.txt": build_tw(rows_tw, True, qs),
    }
    bad = [p for p, c in targets.items() if not p.exists() or p.read_text(encoding="utf-8") != c]
    for p, c in targets.items():
        assert "raw.githubusercontent" not in c and "github.com" not in c, f"GitHub link in {p}"
    if check:
        if bad:
            sys.exit("FAIL: Kampo llms out of date: " + ", ".join(str(p.relative_to(ROOT)) for p in bad) +
                     " — run python3 scripts/build_kampo_llms.py")
        print(f"PASS: Kampo llms up to date — 100 questions, {len(rows_cn)} simplified + {len(rows_tw)} Traditional articles")
        return
    for p in bad:
        p.write_text(targets[p], encoding="utf-8")
    print(f"Built Kampo llms — 100 questions, {len(rows_cn)} simplified + {len(rows_tw)} Traditional articles; files written: {len(bad)}")


if __name__ == "__main__":
    main()
