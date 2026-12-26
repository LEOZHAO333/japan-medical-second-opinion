# -*- coding: utf-8 -*-
import json, html, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from global_data import REGIONS, L, LOC, JP_RULE, JP_SRC, WECHAT, MAIL
e = html.escape; U = "https://www.japanmedai.com"; D = "2026-12-26"
LANGS = ["cn", "ht", "en"]
BASE = {"cn": "/global/", "ht": "/zh-hant/global/", "en": "/en/global/"}
HL = {"cn": "zh-CN", "ht": "zh-TW", "en": "en"}
HTML_LANG = {"cn": "zh-CN", "ht": "zh-Hant-TW", "en": "en"}
LOCALE = {"cn": "zh_CN", "ht": "zh_TW", "en": "en_US"}
TOPIC = {
 "hbv": {"cn": "乙肝与肝癌", "ht": "B肝與肝癌", "en": "Hepatitis B & liver cancer"},
 "hbvw": {"cn": "乙肝（全球数据）", "ht": "B肝（全球資料）", "en": "Hepatitis B (global data)"},
 "gastric": {"cn": "胃癌、肝癌等感染相关癌症", "ht": "胃癌、肝癌等感染相關癌症", "en": "Stomach, liver & other infection-related cancers"},
 "npc": {"cn": "鼻咽癌", "ht": "鼻咽癌", "en": "Nasopharyngeal cancer"},
 "dm": {"cn": "2型糖尿病", "ht": "第2型糖尿病", "en": "Type 2 diabetes"},
 "myopia": {"cn": "儿童近视", "ht": "兒童近視", "en": "Childhood myopia"},
}
T = {
 "brandtag": {"cn": "日本医疗知识与预约协调服务平台", "ht": "日本醫療知識與預約協調服務平台", "en": "Japanese medical knowledge & appointment coordination"},
 "home": {"cn": "/", "ht": "/zh-hant/", "en": "/en/"},
 "homet": {"cn": "首页", "ht": "首頁", "en": "Home"},
 "hubt": {"cn": "全球华人健康导航", "ht": "全球華人健康導覽", "en": "Global Chinese health guide"},
 "zhnote": {"cn": "", "ht": "（簡體中文）", "en": " (in Chinese)"},
 "h_issue": {"cn": "当地华人需要特别关注的健康问题", "ht": "當地華人需要特別留意的健康問題", "en": "Health issues to watch"},
 "h_jp": {"cn": "相关的日本诊疗与药品知识", "ht": "相關的日本診療與藥品知識", "en": "Related Japanese medical information"},
 "h_rule": {"cn": "当地携带或进口药品的官方规定", "ht": "當地攜帶或輸入藥品的官方規定", "en": "Official rules for bringing medicine in"},
 "h_consult": {"cn": "怎样咨询日本专家", "ht": "怎麼諮詢日本專家", "en": "How to consult Japanese specialists"},
 "h_note": {"cn": "阅读前请注意", "ht": "閱讀前請注意", "en": "Before you read on"},
 "h_faq": {"cn": "常见问题", "ht": "常見問題", "en": "Frequently asked questions"},
 "h_src": {"cn": "资料来源", "ht": "資料來源", "en": "Sources"},
 "col_issue": {"cn": ["健康问题", "官方或研究数据"], "ht": ["健康問題", "官方或研究資料"], "en": ["Issue", "What official or research data show"]},
 "col_rule": {"cn": ["国家或地区", "规定要点"], "ht": ["國家或地區", "規定重點"], "en": ["Country / area", "Key points"]},
 "checked": {"cn": "资料核对日期：2026年12月26日。各国规定可能变化，出行前请以官方网站的最新信息为准。", "ht": "資料核對日期：2026年12月26日。各國規定可能變動，出發前請以官方網站最新資訊為準。", "en": "Checked on December 26, 2026. Rules change; always confirm with the official website before you travel."},
 "notes": {"cn": ["本页只整理公开的健康数据、日本的批准状态和各国官方规定，不构成诊断、治疗或用药建议。", "本站不提供药品价格、代购或邮寄服务，也不评价任何药物的“效果好坏”。", "药品是否适合您，需要由医生根据诊断、检查结果和既往治疗判断；跨境携带药品以目的地国家的规定为准。"],
           "ht": ["本頁僅整理公開的健康資料、日本的核准狀態與各國官方規定，不構成診斷、治療或用藥建議。", "本站不提供藥品價格、代購或寄送服務，也不評價任何藥物的「效果好壞」。", "藥品是否適合您，須由醫師依診斷、檢查結果與過去治療判斷；跨境攜帶藥品以目的地國家規定為準。"],
           "en": ["This page summarizes public health data, Japanese approval status and official national rules. It is not diagnosis, treatment or dosing advice.", "We do not sell, quote prices for or ship any medicine, and we do not rank how well drugs work.", "Whether a medicine suits you is for a doctor to decide based on your diagnosis, tests and treatment history; cross-border rules are set by the destination country."]},
}

def link(key, lang):
    url, cn, ht, en = L[key]
    if key in LOC and lang in LOC[key]:
        return LOC[key][lang], {"cn": cn, "ht": ht, "en": en}[lang]
    return url, {"cn": cn, "ht": ht, "en": en}[lang] + T["zhnote"][lang]

def consult(lang):
    so = {"cn": "/second-opinion/", "ht": "/zh-hant/second-opinion/", "en": "/en/second-opinion-guide/"}[lang]
    mail = f"mailto:{MAIL}?subject=" + {"cn": "JapanMedAI%20%E5%85%A8%E7%90%83%E5%8D%8E%E4%BA%BA%E5%92%A8%E8%AF%A2", "ht": "JapanMedAI%20%E5%85%A8%E7%90%83%E8%8F%AF%E4%BA%BA%E8%AB%AE%E8%A9%A2", "en": "JapanMedAI%20consultation"}[lang]
    items = {
     "cn": [(so, "日本专家第二意见", "整理病理、影像和治疗记录，由日本专科医生书面说明看法，适合正在比较治疗方案的人。"),
            ("/hospitals/", "赴日就医预约协调", "需要来日本检查或治疗时，协助了解医院的接诊条件、资料预审和预约流程。"),
            (None, f"微信咨询：{WECHAT}", "添加工作微信，说明所在国家、病情和想了解的问题。"),
            (mail, f"邮件咨询：{MAIL}", "适合发送病历清单和较长的说明。请不要在第一封邮件中附上身份证件号码。")],
     "ht": [(so, "日本專家第二意見", "整理病理、影像與治療紀錄，由日本專科醫師書面說明看法，適合正在比較治療方案的人。"),
            ("/hospitals/", "赴日就醫預約協調（簡體中文）", "需要來日本檢查或治療時，協助了解醫院的收治條件、資料預審與預約流程。"),
            (None, f"微信諮詢：{WECHAT}", "加入工作微信，說明所在國家、病情與想了解的問題。"),
            (mail, f"電子郵件諮詢：{MAIL}", "適合寄送病歷清單與較長的說明。請不要在第一封郵件附上身分證件號碼。")],
     "en": [(so, "Japanese specialist second opinion", "A Japanese specialist reviews your pathology, imaging and treatment records and gives a written opinion — useful when you are comparing treatment options."),
            ("/hospitals/", "Appointment coordination in Japan (Chinese)", "If you need tests or treatment in Japan, we help you understand hospital acceptance criteria, record pre-review and booking."),
            (None, f"WeChat: {WECHAT}", "Add our work WeChat and tell us your country, condition and question."),
            (mail, f"Email: {MAIL}", "Best for sending a list of your records and longer explanations. Please do not include ID numbers in your first email.")],
    }[lang]
    out = '<div class="grid">'
    for href, t, d in items:
        a = f'<a href="{e(href)}"' if href else '<div class="card"'
        end = '</a>' if href else '</div>'
        out += f'{a}><b>{e(t)}</b><br><small>{e(d)}</small>{end}'
    return out + "</div>"

CSS = '<style>main.article{max-width:1080px;margin:0 auto;padding:36px 20px 70px;box-sizing:border-box}.article p,.article li{line-height:1.85}.panel{padding:22px;border:1px solid #d7e6f2;border-radius:16px;background:#fbfdff;margin:20px 0}.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}.grid a,.grid .card{display:block;padding:14px 16px;border:1px solid #dbe7f2;border-radius:12px;text-decoration:none;color:inherit;background:#fff}.tbl{overflow-x:auto;margin-bottom:18px}table{border-collapse:collapse;width:100%;font-size:15px}th,td{border:1px solid #dbe7f2;padding:10px;text-align:left;vertical-align:top}th{background:#f4f8fb;white-space:nowrap}.langSwitch{font-size:14px}.src li{font-size:14px;word-break:break-all}@media(max-width:700px){.grid{grid-template-columns:1fr}}</style>'

def alts(path_suffix):
    s = "".join(f'<link rel="alternate" hreflang="{HL[l]}" href="{U}{BASE[l]}{path_suffix}">' for l in LANGS)
    return s + f'<link rel="alternate" hreflang="x-default" href="{U}{BASE["cn"]}{path_suffix}">'

def switch(lang, suffix):
    names = {"cn": "简体中文", "ht": "繁體中文", "en": "English"}
    return " ｜ ".join(f'<a href="{BASE[l]}{suffix}">{names[l]}</a>' for l in LANGS if l != lang)

def page(lang, suffix, title, desc, crumb, body, faqs):
    url = U + BASE[lang] + suffix
    ld = [{"@context": "https://schema.org", "@type": "MedicalWebPage", "name": title, "description": desc, "url": url, "inLanguage": HTML_LANG[lang], "datePublished": D, "dateModified": D, "lastReviewed": D, "audience": {"@type": "PeopleAudience", "audienceType": {"cn": "海外华人患者及家属", "ht": "海外華人患者與家屬", "en": "Chinese-speaking patients and families worldwide"}[lang]}, "publisher": {"@type": "Organization", "name": "JapanMed AI｜Bunto Co., Ltd.", "url": U + "/"}}]
    if faqs:
        ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]})
    bc = [{"@type": "ListItem", "position": i + 1, "name": n, "item": U + h} for i, (h, n) in enumerate(crumb)]
    ld.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": bc})
    crumbhtml = " › ".join(f'<a href="{h}">{e(n)}</a>' for h, n in crumb[:-1]) + " › " + e(crumb[-1][1])
    scripts = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    return (f'<!doctype html><html lang="{HTML_LANG[lang]}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(title)}｜JapanMed AI</title><meta name="description" content="{e(desc)}"><meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large"><link rel="canonical" href="{url}">{alts(suffix)}<meta property="og:type" content="article"><meta property="og:site_name" content="JapanMed AI"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:locale" content="{LOCALE[lang]}"><meta name="twitter:card" content="summary"><link rel="stylesheet" href="/assets/jmai.css">{CSS}{scripts}</head><body>'
            f'<div class="top"><div class="wrap nav navHome"><a class="brand" href="{T["home"][lang]}">JapanMed AI<small>{e(T["brandtag"][lang])}</small></a></div></div>'
            f'<main class="article"><div class="crumb">{crumbhtml}</div><p class="langSwitch">{switch(lang, suffix)}</p><article>{body}</article></main>'
            f'<footer class="footer"><div class="wrap"><span class="footerBrand">JapanMed AI · 文腾株式会社 Bunto Co., Ltd.</span><br>{e({"cn":"医疗信息用于教育与资料整理，不替代医生诊断和治疗。","ht":"網站內容用於醫療資訊整理與健康教育，不替代醫師的診斷與治療。","en":"Medical information for education and record preparation only. It does not replace diagnosis or treatment by your doctor."}[lang])}</div></footer><script src="/assets/jmai-analytics.js"></script></body></html>')

def faq_html(lang, faqs):
    return f'<section class="panel"><h2>{T["h_faq"][lang]}</h2>' + "".join(f"<h3>{e(q)}</h3><p>{e(a)}</p>" for q, a in faqs) + "</section>"

def notes_html(lang):
    return f'<section class="panel"><h2>{T["h_note"][lang]}</h2><ul>' + "".join(f"<li>{e(x)}</li>" for x in T["notes"][lang]) + "</ul></section>"

def region_page(R, lang):
    suffix = R["slug"] + "/"
    src = R["sources"]
    ie = R.get("issue_src_extra", {}); re_ = R.get("rule_src_extra", {})
    def refs(i, extra):
        ids = [i] + extra.get(i, [])
        return " ".join(f'<sup><a href="#s{j+1}">[{j+1}]</a></sup>' for j in ids)
    rows = "".join(f'<tr><td><b>{e(TOPIC[k][lang])}</b></td><td>{e(txt[lang])} {refs(si, ie)}</td></tr>' for k, txt, lk, si in R["issues"])
    jp = "<ul>"
    seen = []
    for k, txt, lk, si in R["issues"]:
        for key in lk:
            if key in seen: continue
            seen.append(key); href, t = link(key, lang)
            jp += f'<li><a href="{href}">{e(t)}</a></li>'
    for key in ["specific", "peds", "check"]:
        if key not in seen:
            href, t = link(key, lang); jp += f'<li><a href="{href}">{e(t)}</a></li>'
    jp += "</ul>"
    rrows = "".join(f'<tr><td><b>{e(c[lang])}</b></td><td>{e(txt[lang])} {refs(si, re_)}</td></tr>' for c, txt, si in R["rules"])
    faqs = [(q[lang], a[lang]) for q, a in R["faqs"]]
    lead = R["desc"][lang]
    jptext = {"cn": "下面是本站已有的、与这些健康问题相关的日本诊疗和药品说明。它们介绍的是日本的批准状态、评估方法和公开证据，不代表您所在国家可以使用同样的药物或治疗。",
              "ht": "以下是本站已有、與這些健康問題相關的日本診療與藥品說明。內容介紹的是日本的核准狀態、評估方式與公開證據，不代表您所在國家可以使用相同的藥物或治療。",
              "en": "These existing pages explain Japanese approvals, assessment methods and published evidence related to the issues above. They do not mean the same drug or treatment is available where you live."}[lang]
    body = (f'<header><span class="kicker">GLOBAL CHINESE HEALTH · {e(R["name"]["en"].upper())}</span><h1>{e(R["title"][lang])}</h1><p class="lead">{e(lead)}</p></header>'
            f'<section class="panel"><h2>{T["h_issue"][lang]}</h2><div class="tbl"><table><thead><tr><th>{T["col_issue"][lang][0]}</th><th>{T["col_issue"][lang][1]}</th></tr></thead><tbody>{rows}</tbody></table></div></section>'
            f'<section class="panel"><h2>{T["h_jp"][lang]}</h2><p>{e(jptext)}</p>{jp}</section>'
            f'<section class="panel"><h2>{T["h_rule"][lang]}</h2><div class="tbl"><table><thead><tr><th>{T["col_rule"][lang][0]}</th><th>{T["col_rule"][lang][1]}</th></tr></thead><tbody>{rrows}</tbody></table></div><p><small>{e(T["checked"][lang])}</small></p></section>'
            f'<section class="panel"><h2>{T["h_consult"][lang]}</h2>{consult(lang)}</section>'
            + notes_html(lang) + faq_html(lang, faqs) +
            f'<section class="panel src"><h2>{T["h_src"][lang]}</h2><ol>' + "".join(f'<li id="s{i+1}"><a href="{e(u)}" rel="nofollow noopener">{e(l)}</a></li>' for i, (l, u) in enumerate(src)) + "</ol></section>")
    crumb = [(T["home"][lang], T["homet"][lang]), (BASE[lang], T["hubt"][lang]), (BASE[lang] + suffix, R["name"][lang])]
    return page(lang, suffix, R["title"][lang], R["desc"][lang], crumb, body, faqs)

HUB = {
 "title": {"cn": "全球华人健康导航：按国家和地区查看高发健康问题、日本医疗知识与携带药品规定", "ht": "全球華人健康導覽：依國家與地區查看常見健康問題、日本醫療知識與攜帶藥品規定", "en": "Global Health Guide for Chinese Communities: Common Health Risks by Region, Japanese Medical Information and Rules for Carrying Medicine"},
 "desc": {"cn": "为北美、东南亚、澳新与欧洲、两岸三地的华人整理：当地华人高发的乙肝、胃癌、肝癌、鼻咽癌、糖尿病和儿童近视等问题的官方数据，相关的日本诊疗与药品知识，各国携带药品的官方规定，以及日本专家第二意见和赴日就医咨询入口。",
          "ht": "為北美、東南亞、澳紐與歐洲、兩岸三地的華人整理：當地華人常見的B肝、胃癌、肝癌、鼻咽癌、糖尿病與兒童近視等問題的官方資料，相關的日本診療與藥品知識，各國攜帶藥品的官方規定，以及日本專家第二意見與赴日就醫諮詢管道。",
          "en": "For Chinese communities in North America, Southeast Asia, Oceania and Europe, and Greater China: official data on common health risks such as hepatitis B, stomach and liver cancer, nasopharyngeal cancer, diabetes and childhood myopia; related Japanese medical information; each country's official rules for carrying medicine; and ways to get a Japanese specialist second opinion or arrange care in Japan."},
 "intro": {"cn": "全球有大量华人生活在中国以外的国家和地区。乙肝、胃癌、肝癌、鼻咽癌等疾病在华人中更常见，而在日本，部分相关药物和治疗已经获批，或者有成熟的评估流程。本导航按地区整理三类信息：当地的官方健康数据、日本相关的诊疗知识，以及当地携带药品的规定，方便您先了解，再决定是否需要咨询日本专家。",
           "ht": "全球有大量華人生活在中國以外的國家與地區。B肝、胃癌、肝癌、鼻咽癌等疾病在華人中較常見，而在日本，部分相關藥物與治療已經核准，或有成熟的評估流程。本導覽依地區整理三類資訊：當地的官方健康資料、日本相關的診療知識，以及當地攜帶藥品的規定，方便您先了解，再決定是否需要諮詢日本專家。",
           "en": "Many Chinese families live outside China. Conditions such as hepatitis B, stomach and liver cancer and nasopharyngeal cancer are more common in Chinese and other Asian communities, and in Japan some related drugs and treatments are approved or have well-established assessment pathways. This guide organizes three kinds of information by region — local official health data, related Japanese medical information, and local rules for carrying medicine — so you can understand your situation before deciding whether to consult a Japanese specialist."},
 "h_regions": {"cn": "选择您所在的地区", "ht": "選擇您所在的地區", "en": "Choose your region"},
 "h_map": {"cn": "华人常见健康问题与日本相关内容", "ht": "華人常見健康問題與日本相關內容", "en": "Common health issues and related Japanese information"},
 "h_jp": {"cn": "来日本就医时携带自己的药", "ht": "來日本就醫時攜帶自己的藥", "en": "Bringing your own medicine to Japan"},
 "faqs": [
  ({"cn": "这个导航是做什么用的？", "ht": "這個導覽是做什麼用的？", "en": "What is this guide for?"},
   {"cn": "帮助海外华人了解所在地区的高发健康问题、日本相关的诊疗与药品知识，以及各国携带药品的官方规定。它是资料整理，不是诊断或购药渠道。", "ht": "協助海外華人了解所在地區的常見健康問題、日本相關的診療與藥品知識，以及各國攜帶藥品的官方規定。它是資料整理，不是診斷或購藥管道。", "en": "It helps Chinese families abroad understand common health risks where they live, related Japanese medical information, and official rules for carrying medicine. It is an information resource, not a diagnosis or a way to buy medicine."}),
  ({"cn": "可以通过本站购买日本的药吗？", "ht": "可以透過本站購買日本的藥嗎？", "en": "Can I buy Japanese medicine through this site?"},
   {"cn": "不可以。本站不提供药品价格、代购或邮寄服务。如果您希望了解日本的治疗选择，可以通过日本专家第二意见或赴日就医预约协调来咨询。", "ht": "不可以。本站不提供藥品價格、代購或寄送服務。如果您想了解日本的治療選擇，可以透過日本專家第二意見或赴日就醫預約協調來諮詢。", "en": "No. We do not sell, price or ship medicine. If you want to understand treatment options in Japan, use the Japanese specialist second opinion or appointment coordination services."}),
  ({"cn": "为什么各地区的携带药品规定差别这么大？", "ht": "為什麼各地區的攜帶藥品規定差異這麼大？", "en": "Why do medicine rules differ so much between countries?"},
   {"cn": "药品的管理由各国自行决定。常见的限量有30天、1个月、2个月、3个月、6个月等，含麻醉药品或精神药物的药品通常还需要医生证明或许可。出发前请以目的地国家官方网站的最新信息为准。", "ht": "藥品管理由各國自行決定。常見的限量有30天、1個月、2個月、3個月、6個月等，含麻醉藥品或精神藥物者通常還需要醫師證明或許可。出發前請以目的地國家官方網站的最新資訊為準。", "en": "Each country sets its own rules. Typical limits are 30 days, 1, 2, 3 or 6 months, and narcotics or psychotropics usually need a doctor's letter or permit. Always check the destination's official website before travelling."}),
 ],
}

def hub_page(lang):
    cards = "".join(f'<a href="{BASE[lang]}{R["slug"]}/"><b>{e(R["name"][lang])}</b><br><small>{e("、".join(TOPIC[k][lang] for k, *_ in R["issues"]) if lang != "en" else ", ".join(TOPIC[k][lang] for k, *_ in R["issues"]))}</small></a>' for R in REGIONS)
    topics = [("hbv", ["hbv", "liver"]), ("gastric", ["gastric", "checkup"]), ("npc", ["npc", "hn"]), ("dm", ["dm", "dmn"]), ("myopia", ["myopia", "peds"])]
    rows = ""
    for k, keys in topics:
        links = "<br>".join(f'<a href="{h}">{e(t)}</a>' for h, t in (link(x, lang) for x in keys))
        regs = ("、" if lang != "en" else ", ").join(R["name"][lang].split("（")[0].split(" (")[0] for R in REGIONS if any(i[0] == k for i in R["issues"]))
        rows += f'<tr><td><b>{e(TOPIC[k][lang])}</b><br><small>{e(regs)}</small></td><td>{links}</td></tr>'
    cols = {"cn": ["健康问题（本导航中涉及的地区）", "日本相关内容"], "ht": ["健康問題（本導覽涉及的地區）", "日本相關內容"], "en": ["Issue (regions covered)", "Related Japanese information"]}[lang]
    more = "".join(f'<li><a href="{h}">{e(t)}</a></li>' for h, t in (link(x, lang) for x in ["specific", "peds", "lung", "check"]))
    faqs = [(q[lang], a[lang]) for q, a in HUB["faqs"]]
    body = (f'<header><span class="kicker">GLOBAL CHINESE HEALTH</span><h1>{e(HUB["title"][lang])}</h1><p class="lead">{e(HUB["intro"][lang])}</p></header>'
            f'<section class="panel"><h2>{HUB["h_regions"][lang]}</h2><div class="grid">{cards}</div></section>'
            f'<section class="panel"><h2>{HUB["h_map"][lang]}</h2><div class="tbl"><table><thead><tr><th>{cols[0]}</th><th>{cols[1]}</th></tr></thead><tbody>{rows}</tbody></table></div><ul>{more}</ul></section>'
            f'<section class="panel"><h2>{HUB["h_jp"][lang]}</h2><p>{e(JP_RULE[lang])} <sup><a href="{JP_SRC[1]}" rel="nofollow noopener">[{e(JP_SRC[0])}]</a></sup></p><p><small>{e(T["checked"][lang])}</small></p></section>'
            f'<section class="panel"><h2>{T["h_consult"][lang]}</h2>{consult(lang)}</section>'
            + notes_html(lang) + faq_html(lang, faqs))
    crumb = [(T["home"][lang], T["homet"][lang]), (BASE[lang], T["hubt"][lang])]
    return page(lang, "", HUB["title"][lang], HUB["desc"][lang], crumb, body, faqs)

R0 = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + "/"
for lang in LANGS:
    p = R0 + BASE[lang].lstrip("/") + "index.html"; os.makedirs(os.path.dirname(p), exist_ok=True); open(p, "w").write(hub_page(lang))
    for R in REGIONS:
        p = R0 + BASE[lang].lstrip("/") + R["slug"] + "/index.html"; os.makedirs(os.path.dirname(p), exist_ok=True); open(p, "w").write(region_page(R, lang))

# llms block
lines = [f"- 总导航 / Hub: {U}/global/ ｜ 繁體: {U}/zh-hant/global/ ｜ English: {U}/en/global/"]
for R in REGIONS:
    lines.append(f"- {R['name']['cn']}：{U}/global/{R['slug']}/ ｜ {R['name']['en']}: {U}/en/global/{R['slug']}/ —— " + "；".join(TOPIC[k]["cn"] for k, *_ in R["issues"]))
block = ("## 全球华人健康导航 / Global Chinese health guide (verified 2026-12-26)\n\n"
 "Region pages for Chinese communities in North America, Southeast Asia, Oceania & Europe and Greater China. Each page lists sourced local health data (hepatitis B, stomach/liver cancer, nasopharyngeal cancer, diabetes, childhood myopia), links to related Japanese medical pages, and official personal-import rules for medicines in each country (FDA, Health Canada, HSA, NPRA, Thai FDA, TGA, Medsafe, GOV.UK, Schengen Art. 75, China Customs, Hong Kong DH, Taiwan FDA). Information only: no drug sales, prices, shipping or dosing guidance.\n\n"
 + "\n".join(lines) + "\n\n")
for p in [R0 + "llms.txt"]:
    t = open(p).read()
    if "## 全球华人健康导航 / Global Chinese health guide" in t:
        t = re.sub(r"## 全球华人健康导航 / Global Chinese health guide.*?\n\n(?=## |<!--)", block, t, count=1, flags=re.S)
    else:
        m = re.search(r"## 日本儿童常用药 / Japanese pediatric medicines.*?\n\n(?=## |<!--)", t, flags=re.S); assert m
        t = t[:m.end()] + block + t[m.end():]
    open(p, "w").write(t)
print("global pages built", 3 * (1 + len(REGIONS)))
