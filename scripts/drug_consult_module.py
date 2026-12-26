#!/usr/bin/env python3
"""药品页「用药咨询」模块（2026-12-26 定位调整：药品信息引流 → 私域咨询）。

网站只提供药品信息，不做线上交易、不标价格；个别用药问题统一转到微信 / 邮件咨询。
由 build_guides.py（药品类指南）、build_kampo_articles.py（新药、汉方长文）调用。
文案不得出现购买、价格、邮寄、剂量等字样。
"""
import html

WECHAT = "Japanyao111"
EMAIL = "wenteng33333@gmail.com"
TEXT = {
    "drug": ("对这款药还有疑问？",
             "不同国家和地区的批准情况、处方规则和入境携带规定都不一样。如果想进一步了解这款药在日本的使用情况，"
             "可以添加微信 " + WECHAT + " 或发邮件至 " + EMAIL + "，简单说明所在国家或地区和医生的诊断。"),
    "kampo": ("对这个汉方还有疑问？",
              "日本汉方的适应证和注意事项以说明书为准，同名方剂不同厂家的规格也可能不同。如果想进一步了解，"
              "可以添加微信 " + WECHAT + " 或发邮件至 " + EMAIL + "，简单说明所在国家或地区和目前的情况。"),
}
TAIL = "本站只提供药品信息，不在线销售药品，也不标示价格；具体用药请遵从当地医生的处方。"


def consult_html(kind="drug", pid=""):
    h, t = TEXT[kind]
    tag = html.escape(f"{kind}_consult_{pid}".rstrip("_"))
    return (f'<section class="evidencePanel drugConsult"><h2>{h}</h2><p>{html.escape(t + TAIL)}</p>'
            f'<p><a href="mailto:{EMAIL}" data-jmai-track="consult" data-jmai-id="{tag}_email" data-jmai-position="article_footer">发邮件咨询 →</a> '
            f'<a href="/#contact" data-jmai-track="consult" data-jmai-id="{tag}_wechat" data-jmai-position="article_footer">查看微信咨询方式 →</a></p></section>')
