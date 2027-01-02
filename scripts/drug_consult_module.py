#!/usr/bin/env python3
"""药品页「用药咨询」模块（2026-12-26 定位调整：药品信息引流 → 私域咨询）。

网站只提供药品信息，不做线上交易、不标价格；个别用药问题统一转到微信 / 邮件咨询。
由 build_guides.py（药品类指南）、build_kampo_articles.py（新药、汉方长文）调用；
直接运行 python3 scripts/drug_consult_module.py [--check] 给新药、汉方 001–050 静态页补模块。
文案不得出现购买、价格、邮寄、剂量等字样。
"""
import html

WECHAT = "Japanyao111"
EMAIL = "wenteng33333@gmail.com"
TEXT = {
    "drug": ("对这款药还有疑问？",
             "不同国家和地区的批准情况、处方规则和入境携带规定都不一样。如果想进一步了解这款药在日本的使用情况，"
             "可以添加微信 " + WECHAT + " 或发邮件至 " + EMAIL + "，简单说明所在国家或地区和想了解的公开资料。初次联系不需要提供诊断、病历或身份证件。"),
    "kampo": ("对这个汉方还有疑问？",
              "日本汉方的适应证和注意事项以说明书为准，同名方剂不同厂家的规格也可能不同。如果想进一步了解，"
              "可以添加微信 " + WECHAT + " 或发邮件至 " + EMAIL + "，简单说明所在国家或地区和想了解的公开资料。初次联系不需要提供诊断、病历或身份证件。"),
}
TAIL = "本站只提供药品信息，不在线销售药品，也不标示价格；具体用药请遵从当地医生的处方。"


# 受控药品（中国第二类精神药品等）：只保留中立知识，不放咨询入口、不在首页和慢病导航推荐（2026-12-31 合规复核）
CONTROLLED = {"/guide/063/": "纳呋拉啡（Nalfurafine）", "/guide/095/": "地西泮（Diazepam）"}


def controlled_html(url):
    name = CONTROLLED[url]
    return ('<section class="evidencePanel controlledNote"><h2>关于管制类药品的说明</h2><p>'
            + html.escape(name + "在中国大陆属于第二类精神药品，在其他国家和地区也可能受管制。本页只介绍日本的公开药品资料，"
                          "本站不提供这类药品的咨询、代购或寄送服务；是否需要使用，请向当地执业医师就诊。") + '</p></section>')


def consult_html(kind="drug", pid=""):
    h, t = TEXT[kind]
    tag = html.escape(f"{kind}_consult_{pid}".rstrip("_"))
    return (f'<section class="evidencePanel drugConsult"><h2>{h}</h2><p>{html.escape(t + TAIL)}</p>'
            f'<p><a href="mailto:{EMAIL}" data-jmai-track="consult" data-jmai-id="{tag}_email" data-jmai-position="article_footer">发邮件咨询 →</a> '
            f'<a href="/#contact" data-jmai-track="consult" data-jmai-id="{tag}_wechat" data-jmai-position="article_footer">查看微信咨询方式 →</a></p></section>')


# ---- 给早期静态页补模块（2026-12-26 Leo 确认：新药 001–050、汉方 001–050 也要加） ----
MARK = 'class="evidencePanel drugConsult"'


def static_targets(root):
    for sec, kind in (("medicines", "drug"), ("kampo", "kampo")):
        for p in sorted((root / sec).glob("[0-9][0-9][0-9]/index.html")):
            if int(p.parent.name) <= 50:  # 051 起由 build_kampo_articles.py 生成
                yield kind, p


def insert(html_, kind, pid):
    if MARK in html_:
        return html_
    mod = consult_html(kind, pid)
    for anchor in ('<section class="decisionPath">', '</article>', '</main>'):
        if anchor in html_:
            return html_.replace(anchor, mod + anchor, 1)
    return html_


def main():
    import pathlib, sys
    root = pathlib.Path(__file__).resolve().parents[1]
    check = "--check" in sys.argv
    missing, n = [], 0
    for kind, p in static_targets(root):
        old = p.read_text(encoding="utf-8")
        new = insert(old, kind, p.parent.name)
        if MARK not in new:
            sys.exit("no anchor: " + str(p.relative_to(root)))
        if new != old:
            if check:
                missing.append(str(p.relative_to(root)))
            else:
                p.write_text(new, encoding="utf-8"); n += 1
    if check:
        if missing:
            sys.exit("drug consult module missing: " + ", ".join(missing[:10]))
        print("PASS: drug consult module present on early medicines/kampo pages"); return
    print("drug consult module inserted into", n, "pages")


if __name__ == "__main__":
    main()
