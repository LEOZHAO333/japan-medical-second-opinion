import json,html,re
e=html.escape; U="https://www.japanmedai.com"
# (area, guide_id or None, 中文名, 日文名, 英文通用名, 用于, 日本上市企业(原研备注), 日本批准, 海外状态)
D=[
("眼科",'059',"低浓度阿托品","リジュセアミニ点眼液0.025%","Atropine sulfate hydrate","延缓儿童近视进展","参天制药","2024-12-27","欧盟、英国批准的是另一款0.01%产品；美国FDA未批准"),
("眼科",'065',"地夸磷索","ジクアス点眼液3%","Diquafosol sodium","干眼症","参天制药（美国Inspire公司授权）","2010-04","中国2017年批准进口，已有国产仿制药；韩国已批准；美国未获批"),
("眼科",'066',"利帕舒地","グラナテック点眼液0.4%","Ripasudil hydrochloride hydrate","青光眼、高眼压（其他药物效果不足时）","兴和（DWTI创制）","2014-09-26，全球首个ROCK抑制剂","泰国、新加坡、马来西亚已上市，韩国已批准；美国未批准"),
("肝病与肾病",'063',"纳呋拉啡","レミッチ","Nalfurafine hydrochloride","透析患者、慢性肝病患者的难治性瘙痒","东丽（原研）","2009-01 透析；2015-05 慢性肝病","中国仅批准透析瘙痒，并按第二类精神药品管理；美国未批准"),
("神经",'064',"超大剂量甲钴胺","ロゼバラミン筋注用25mg","Mecobalamin","延缓渐冻症（ALS）功能障碍进展","卫材","2024-09-24，全球首批","美国未批准"),
("神经",'067',"他替瑞林","セレジスト","Taltirelin hydrate","改善脊髓小脑变性的共济失调","田边三菱制药（原研）","2000-07，全球首个口服TRH衍生物","韩国有同成分产品；未检索到美国、欧盟批准"),
("神经",'068',"米罗巴林","タリージェ","Mirogabalin besilate","神经障碍性疼痛","第一三共（原研）","2019-01","韩国、台湾、中国大陆已批准；美国未批准"),
("代谢",'069',"依帕司他","キネダック","Epalrestat","糖尿病周围神经病变","アルフレッサ ファーマ（小野药品原研）","1992-01","中国已有多家国产仿制药；美国未批准"),
("代谢",'070',"伊美格列汀","ツイミーグ","Imeglimin hydrochloride","2型糖尿病","住友制药（法国Poxel公司授权）","2021-06-23，全球首批","印度2022年已批准；美国、欧盟未批准"),
("代谢",'071',"佩玛贝特","パルモディア","Pemafibrate","高脂血症","兴和（原研）","2017-07，全球首批","中国2025年已批准；美国未批准"),
("癌症",'060',"阿那莫林","エドルミズ錠50mg","Anamorelin hydrochloride","四种癌症的恶病质（消瘦、食欲不振）","小野药品（瑞士Helsinn公司授权）","2021-01-22","欧盟2017年拒批；美国未批准"),
("癌症",'061',"伐美妥司他","エザルミア","Valemetostat tosilate","复发难治的成人T细胞白血病/淋巴瘤、外周T细胞淋巴瘤","第一三共（原研）","2022-09；2024-06 增加PTCL","全球首个EZH1/EZH2双重抑制剂；未检索到美国、欧盟批准"),
("癌症",'062',"皮米司匹","ジェセリ錠40mg","Pimitespib","标准靶向药治疗后进展的胃肠间质瘤","大鹏药品（原研）","2022-06-20，全球首批","未检索到美国、欧盟、中国批准"),
("癌症",'072',"他苏格拉替尼","タスフィゴ錠35mg","Tasurgratinib succinate","FGFR2融合基因阳性的胆道癌","卫材（原研）","2024-09，全球首批","中国上市申请已受理；未检索到美国、欧盟批准"),
("皮肤科",'073',"德戈替尼","コレクチム軟膏0.5%・0.25%","Delgocitinib","特应性皮炎（成人和儿童）","盐野义制药（日本烟草原研）","2020-01-23，全球首个外用JAK抑制剂","欧盟、美国、中国只批准同成分乳膏用于慢性手部湿疹；特应性皮炎适应症为日本独有"),
]
areas=["眼科","肝病与肾病","神经","代谢","癌症","皮肤科"]
title="日本特色药：日本首批或日本独有适应症的药品一览"
desc="汇总在日本全球首批、或部分适应症目前只在日本获批的15款药品，按眼科、肝病与肾病、神经、代谢、癌症、皮肤科分类，列出日文名、英文通用名、日本上市企业、日本批准时间与海外状态。仅说明监管状态，不构成购买、供应或用药建议。"
def link(d): return f'/guide/{d[1]}/' if d[1] else None
items=[]
for i,d in enumerate(D):
    it={"@type":"Drug","name":d[3],"proprietaryName":d[3],"nonProprietaryName":d[4],"alternateName":d[2],"manufacturer":{"@type":"Organization","name":re.sub(r"（.*）","",d[6])}}
    li={"@type":"ListItem","position":i+1,"item":it}
    if d[1]: it["url"]=U+link(d); li["url"]=U+link(d)
    items.append(li)
ld={"@context":"https://schema.org","@type":"CollectionPage","name":title,"description":desc,"url":U+"/medicines/japan-specific/","inLanguage":"zh-CN","datePublished":"2026-12-26","dateModified":"2026-12-26","publisher":{"@type":"Organization","name":"JapanMedAI｜文腾株式会社","url":U+"/"},"mainEntity":{"@type":"ItemList","numberOfItems":len(D),"itemListElement":items}}
bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"首页","item":U+"/"},{"@type":"ListItem","position":2,"name":"日本新药与新疗法","item":U+"/medicines/"},{"@type":"ListItem","position":3,"name":"日本特色药","item":U+"/medicines/japan-specific/"}]}
sections=""
for a in areas:
    rows=""
    for d in D:
        if d[0]!=a: continue
        l=link(d); det=f'<a href="{l}">详细解读 →</a>' if l else '<span class="soon">整理中</span>'
        rows+=f'<tr><td><b>{e(d[3])}</b><br><small>{e(d[2])}／{e(d[4])}</small></td><td>{e(d[5])}</td><td>{e(d[6])}</td><td>{e(d[7])}</td><td>{e(d[8])}</td><td>{det}</td></tr>'
    sections+=f'<h3>{e(a)}</h3><div class="tbl"><table><thead><tr><th>药品（日文名／中文名／通用名）</th><th>用于</th><th>日本上市企业</th><th>日本批准</th><th>海外状态</th><th>详细页</th></tr></thead><tbody>{rows}</tbody></table></div>'
n_live=sum(1 for d in D if d[1])
page=f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(title)}｜JapanMedAI</title><meta name="description" content="{e(desc)}"><meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large"><link rel="canonical" href="{U}/medicines/japan-specific/"><meta property="og:type" content="website"><meta property="og:site_name" content="JapanMedAI"><meta property="og:title" content="{e(title)}｜JapanMedAI"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{U}/medicines/japan-specific/"><meta name="twitter:card" content="summary"><script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script><script type="application/ld+json">{json.dumps(bc,ensure_ascii=False)}</script><link rel="stylesheet" href="/assets/jmai.css"><style>.article{{max-width:1080px;margin:auto;padding:42px 20px 70px}}.article p,.article li{{line-height:1.85}}.panel{{padding:22px;border:1px solid #d7e6f2;border-radius:16px;background:#fbfdff;margin:20px 0}}.grid{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}}.grid a{{display:block;padding:14px 16px;border:1px solid #dbe7f2;border-radius:12px;text-decoration:none;color:inherit}}.tbl{{overflow-x:auto;margin-bottom:18px}}table{{border-collapse:collapse;width:100%;font-size:15px}}th,td{{border:1px solid #dbe7f2;padding:10px;text-align:left;vertical-align:top}}th{{background:#f4f8fb}}.soon{{color:#8a97a5}}@media(max-width:700px){{.grid{{grid-template-columns:1fr}}}}</style></head><body><div class="top"><div class="wrap nav"><a class="brand" href="/">JapanMed AI<small>日本医疗知识与预约协调服务平台</small></a></div></div><main class="article"><div class="crumb"><a href="/">首页</a> › <a href="/medicines/">日本新药与新疗法</a> › 日本特色药</div><article><header><span class="kicker">JAPAN-SPECIFIC MEDICINES</span><h1>{e(title)}</h1><p class="lead">这里汇总了{len(D)}款在日本全球首批，或部分适应症目前只在日本获批的药品，覆盖眼科、肝病与肾病、神经、代谢、癌症和皮肤科六个领域。每一款都列出日文商品名、英文通用名、日本上市企业、日本批准时间和海外状态，核对日期为2026年12月25日。</p></header><section class="panel"><h2>什么是“日本特色药”</h2><p>本页收录的药品至少符合下面一条：</p><ul><li><b>全球首批</b>：日本是世界上第一个批准它的国家，例如治疗渐冻症的超大剂量甲钴胺、治疗胃肠间质瘤的皮米司匹。</li><li><b>日本独有适应症</b>：其他国家也有这个药，但某个用途目前只在日本获批，例如レミッチ用于慢性肝病瘙痒。</li><li><b>美国尚未批准</b>：在日本已是正式处方药，美国FDA尚未批准，例如低浓度阿托品、米罗巴林。</li></ul><p>其中不少是日本药企原研；也有海外企业原研、在日本最先获批的药品，表中“日本上市企业”一栏已注明授权来源。只能在医院内使用的治疗（如BNCT、iPS细胞产品）另见<a href="/bnct/">BNCT专题</a>和<a href="/ips/">iPS再生医疗专题</a>。</p></section><section class="panel"><h2>药品一览</h2>{sections}<p><small>“未检索到批准”指截至核对日期的公开检索结果；海外状态会变化，引用前请核对各国监管机构的最新记录。</small></p></section><section class="panel"><h2>阅读这些页面前请注意</h2><ul><li>这些页面只说明日本的批准状态和公开临床证据，不代表药品在其他国家可以购买、使用或进口。</li><li>是否适合某位患者，需要由医生根据诊断、既往治疗和身体状况判断。</li><li>跨境携带或进口药品的规则由目的地国家决定。例如美国FDA对个人进口有严格条件，中国自2024年7月1日起将纳呋拉啡列入第二类精神药品管理。</li><li>本站不提供药品价格、购买或邮寄服务。</li></ul></section><section class="panel"><h2>下一步</h2><p>如果您正在考虑在日本就诊或听取日本专家意见，可以先整理病历和既往治疗记录。 对日本用药还有疑问，可以添加微信 Japanyao111 或发邮件至 wenteng33333@gmail.com 咨询。本站只提供药品信息，不在线销售药品，也不标示价格。</p><div class="grid"><a href="/second-opinion/">了解日本专家第二意见 →</a><a href="/medicines/indication-check/">日本新药适应证怎么核对 →</a></div></section></article></main><footer class="footer"><div class="wrap footerInner"><img class="footerLogo" src="/assets/bunto-official-logo.png" alt="BUNTO.CO 文腾株式会社"><div><span class="footerBrand">JapanMed AI · 文腾株式会社 Bunto Co., Ltd.</span><br>医疗信息用于教育与资料整理，不替代医生诊断和治疗。</div></div></footer><script src="/assets/jmai-analytics.js"></script></body></html>'''
open('medicines/japan-specific/index.html','w').write(page)
# llms block regenerate
lines=[]
for d in D:
    tail=f"：{U}{link(d)}" if d[1] else "（详细页整理中）"
    lines.append(f"- {d[2]}（{d[3]} / {d[4]}，{d[6]}）：{d[5]}；日本批准 {d[7]}；{d[8]}{tail}")
block=("## 日本特色药 / Japan-specific medicines (verified 2026-12-25)\n\n"
"These pages describe Japanese approval status only. They are not supply, purchase, import or eligibility guidance. Cross-border rules depend on the destination country and must be checked separately.\n\n"
f"- 专题页 / Hub（{len(D)}款）: {U}/medicines/japan-specific/\n"+"\n".join(lines)+"\n\n")
for p in ['llms.txt','medicines/llms.txt']:
    t=open(p).read()
    t2=re.sub(r"## 日本特色药 / Japan-specific medicines.*?\n\n(?=## |<!--)",block,t,count=1,flags=re.S)
    assert "日本特色药 / Japan" in t,p; open(p,"w").write(t2)
print(len(D),n_live)

# ---------- zh-Hant and English editions ----------
import sys; import os as _o;sys.path.insert(0,_o.path.dirname(_o.path.abspath(__file__))); from i18n import HANT, EN
assert len(HANT)==len(D)==len(EN)
ALT={"zh-CN":U+"/medicines/japan-specific/","zh-TW":U+"/zh-hant/japan-specific-medicines/","en":U+"/en/japan-specific-medicines/"}
def alts(): return "".join(f'<link rel="alternate" hreflang="{k}" href="{v}">' for k,v in ALT.items())+f'<link rel="alternate" hreflang="x-default" href="{ALT["zh-CN"]}">'
CSS='<style>main.article{max-width:1080px;margin:0 auto;padding:36px 20px 70px;box-sizing:border-box}.article p,.article li{line-height:1.85}.panel{padding:22px;border:1px solid #d7e6f2;border-radius:16px;background:#fbfdff;margin:20px 0}.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}.grid a{display:block;padding:14px 16px;border:1px solid #dbe7f2;border-radius:12px;text-decoration:none;color:inherit}.tbl{overflow-x:auto;margin-bottom:18px}table{border-collapse:collapse;width:100%;font-size:15px}th,td{border:1px solid #dbe7f2;padding:10px;text-align:left;vertical-align:top}th{background:#f4f8fb}.soon{color:#8a97a5}.langSwitch{font-size:14px}@media(max-width:700px){.grid{grid-template-columns:1fr}}</style>'
def build(lang,T,L):
    url=ALT[lang]
    items=[]
    for i,(d,t) in enumerate(zip(D,T)):
        it={"@type":"Drug","name":d[3],"proprietaryName":d[3],"nonProprietaryName":d[4],"alternateName":t[1],"manufacturer":{"@type":"Organization","name":re.sub(r"[（(].*[）)]","",t[3]).strip()}}
        li={"@type":"ListItem","position":i+1,"item":it}
        if d[1]: it["url"]=U+f"/guide/{d[1]}/"; li["url"]=it["url"]
        items.append(li)
    ldj={"@context":"https://schema.org","@type":"CollectionPage","name":L["title"],"description":L["desc"],"url":url,"inLanguage":L["inlang"],"datePublished":"2026-12-26","dateModified":"2026-12-26","publisher":{"@type":"Organization","name":L["pub"],"url":U+"/"},"mainEntity":{"@type":"ItemList","numberOfItems":len(D),"itemListElement":items}}
    secs=""
    for a in L["areas"]:
        rows=""
        for d,t in zip(D,T):
            if t[0]!=a: continue
            det=f'<a href="/guide/{d[1]}/">{L["det"]}</a>' if d[1] else f'<span class="soon">{L["soon"]}</span>'
            rows+=f'<tr><td><b>{e(d[3])}</b><br><small>{e(t[1])} / {e(d[4])}</small></td><td>{e(t[2])}</td><td>{e(t[3])}</td><td>{e(t[4])}</td><td>{e(t[5])}</td><td>{det}</td></tr>'
        secs+=f'<h3>{e(a)}</h3><div class="tbl"><table><thead><tr>'+"".join(f'<th>{e(h)}</th>' for h in L["cols"])+f'</tr></thead><tbody>{rows}</tbody></table></div>'
    pg=(f'<!doctype html><html lang="{L["htmllang"]}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(L["title"])} | JapanMed AI</title><meta name="description" content="{e(L["desc"])}"><meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large"><link rel="canonical" href="{url}">{alts()}<meta property="og:type" content="website"><meta property="og:site_name" content="JapanMed AI"><meta property="og:title" content="{e(L["title"])}"><meta property="og:description" content="{e(L["desc"])}"><meta property="og:url" content="{url}"><meta property="og:locale" content="{L["locale"]}"><meta name="twitter:card" content="summary"><link rel="stylesheet" href="/assets/jmai.css">{CSS}<script type="application/ld+json">{json.dumps(ldj,ensure_ascii=False)}</script></head><body>'
        f'<div class="top"><div class="wrap nav navHome"><a class="brand" href="{L["home"]}">JapanMed AI<small>{e(L["tag"])}</small></a><nav class="navMenu">{L["nav"]}</nav></div></div>'
        f'<main class="article"><div class="crumb">{L["crumb"]}</div><p class="langSwitch">{L["switch"]}</p><article><header><span class="kicker">JAPAN-SPECIFIC MEDICINES</span><h1>{e(L["title"])}</h1><p class="lead">{L["lead"]}</p></header>'
        f'<section class="panel"><h2>{L["h_what"]}</h2>{L["what"]}</section>'
        f'<section class="panel"><h2>{L["h_list"]}</h2>{secs}<p><small>{L["note"]}</small></p></section>'
        f'<section class="panel"><h2>{L["h_warn"]}</h2><ul>{"".join(f"<li>{x}</li>" for x in L["warn"])}</ul></section>'
        f'<section class="panel"><h2>{L["h_next"]}</h2><p>{L["next"]}</p><div class="grid">{L["nextlinks"]}</div></section></article></main>'
        f'<footer class="footer"><div class="wrap"><span class="footerBrand">{L["foot"]}</span><br>{L["footnote"]}</div></footer><script src="/assets/jmai-analytics.js"></script></body></html>')
    return pg
HL=dict(htmllang="zh-Hant-TW",inlang="zh-Hant",locale="zh_TW",pub="JapanMed AI｜文騰株式會社",home="/zh-hant/",tag="日本醫療知識與預約協調服務平台",
 nav='<a href="/zh-hant/">首頁</a><a href="/zh-hant/second-opinion-guide/">第二意見指南</a><a href="/zh-hant/bnct-guide/">BNCT評估指南</a>',
 crumb='<a href="/zh-hant/">首頁</a> › 日本特色藥',switch='<a href="/medicines/japan-specific/">简体中文</a> ｜ <a href="/en/japan-specific-medicines/">English</a>',
 title="日本特色藥：在日本全球首度核准或日本獨有適應症的藥品一覽",
 desc="整理15款在日本全球首度核准、或部分適應症目前只在日本核准的藥品，依眼科、肝病與腎臟病、神經、代謝、癌症、皮膚科分類，列出日文商品名、英文學名、日本上市廠商、日本核准時間與海外狀態。僅說明法規核准狀態，不構成購買、供貨或用藥建議。",
 lead="這裡整理了15款在日本全球首度核准，或部分適應症目前只在日本核准的藥品，涵蓋眼科、肝病與腎臟病、神經、代謝、癌症和皮膚科六大領域。每一款都列出日文商品名、英文學名、日本上市廠商、日本核准時間與海外狀態，資料核對日期為2026年12月25日。",
 h_what="什麼是「日本特色藥」",
 what='<p>本頁收錄的藥品至少符合以下一項：</p><ul><li><b>全球首度核准</b>：日本是全世界第一個核准的國家，例如治療漸凍症的超高劑量甲鈷胺、治療胃腸道基質瘤的Pimitespib。</li><li><b>日本獨有適應症</b>：其他國家也有這款藥，但某個用途目前只在日本核准，例如Nalfurafine用於慢性肝病引起的皮膚搔癢。</li><li><b>美國尚未核准</b>：在日本已是正式處方藥，但美國FDA尚未核准，例如低濃度阿托平、Mirogabalin。</li></ul><p>其中不少是日本藥廠原廠研發，也有海外藥廠研發、在日本率先核准的藥品，表中「日本上市廠商」一欄已註明授權來源。只能在醫院內進行的治療（如BNCT、iPS細胞產品），請參考<a href="/zh-hant/bnct-guide/">BNCT評估指南</a>與<a href="/zh-hant/ips-guide/">iPS再生醫療指南</a>。</p>',
 h_list="藥品一覽",areas=["眼科","肝病與腎臟病","神經","代謝","癌症","皮膚科"],
 cols=["藥品（日文商品名／中文／英文學名）","適用於","日本上市廠商","日本核准","海外狀態","詳細說明"],det="詳細解讀（簡體中文）→",soon="整理中",
 note="「查無核准紀錄」指截至核對日期的公開查詢結果；海外狀態可能變動，引用前請以各國主管機關的最新紀錄為準。",
 h_warn="閱讀前請注意",warn=["本頁僅說明日本的核准狀態與公開臨床資料，不代表這些藥品在其他國家或地區可以購買、使用或輸入。","是否適合個別患者，須由醫師依診斷、過去治療與身體狀況判斷。","攜帶或輸入藥品的規定由目的地國家決定。例如美國FDA對個人輸入有嚴格條件；中國大陸自2024年7月1日起將納呋拉啡列為第二類精神藥品管理。","本站不提供藥品價格、代購或寄送服務。"],
 h_next="下一步",next="如果您正在考慮赴日就醫或聽取日本專科醫師的意見，可以先整理病歷與過去的治療紀錄。 對日本用藥還有疑問，可以加微信 Japanyao111 或寄電子郵件至 wenteng33333@gmail.com 詢問。本站只提供藥品資訊，不在線上販售藥品，也不標示價格。",
 nextlinks='<a href="/zh-hant/second-opinion-guide/">日本專家第二意見指南 →</a><a href="/zh-hant/second-opinion/">日本專家第二意見 →</a>',
 foot="JapanMed AI · 文騰株式會社 Bunto Co., Ltd.",footnote="網站內容用於醫療資訊整理與健康教育，不替代醫師的診斷與治療。")
EL=dict(htmllang="en",inlang="en",locale="en_US",pub="JapanMed AI | Bunto Co., Ltd.",home="/en/",tag="Japanese specialist decision support",
 nav='<a href="/en/">Home</a><a href="/en/second-opinion-guide/">Second opinion guide</a><a href="/en/bnct-guide/">BNCT guide</a>',
 crumb='<a href="/en/">Home</a> › Japan-specific medicines',switch='<a href="/medicines/japan-specific/">简体中文</a> | <a href="/zh-hant/japan-specific-medicines/">繁體中文</a>',
 title="Japan-Specific Medicines: Drugs Approved First — or Only — in Japan",
 desc="A reference list of 15 medicines that Japan approved before any other country, or that carry an indication currently approved only in Japan, grouped by eye, liver and kidney, neurology, metabolic, cancer and dermatology. Each entry lists the Japanese brand name, generic name, Japanese marketer, approval date and status elsewhere. Regulatory information only — not an offer to sell or ship medicine.",
 lead="This page lists 15 medicines that Japan approved before any other country, or that have at least one use currently approved only in Japan. They span six areas: eye, liver and kidney, neurology, metabolic disease, cancer and dermatology. For each one you will find the Japanese brand name, the generic name, the company that markets it in Japan, the Japanese approval date and its status elsewhere. Information was checked on December 25, 2026.",
 h_what="What counts as a Japan-specific medicine",
 what='<p>Every medicine on this page meets at least one of these criteria:</p><ul><li><b>World-first approval</b> — Japan was the first country to approve it, such as ultra-high-dose mecobalamin for ALS and pimitespib for GIST.</li><li><b>Japan-only indication</b> — the drug exists elsewhere, but a specific use is approved only in Japan, such as nalfurafine for itch caused by chronic liver disease.</li><li><b>Not yet FDA-approved</b> — it is a standard prescription drug in Japan but has not been approved in the United States, such as low-dose atropine and mirogabalin.</li></ul><p>Many were discovered by Japanese companies; others were discovered abroad and approved first in Japan. The “Marketed in Japan by” column notes where a product was licensed in. Hospital-only treatments such as BNCT are covered in our <a href="/en/bnct-guide/">BNCT guide</a>.</p>',
 h_list="The list",areas=["Eye","Liver & kidney","Neurology","Metabolic","Cancer","Dermatology"],
 cols=["Medicine (Japanese brand / common name / generic)","Used for","Marketed in Japan by","Japan approval","Status elsewhere","Details"],det="Read more (Chinese) →",soon="Coming soon",
 note="“No US approval found” reflects public records as of the check date. Approval status changes; confirm with the relevant regulator before citing.",
 h_warn="Before you read on",warn=["This page describes Japanese regulatory status and published clinical data only. It does not mean a medicine can be bought, used or imported anywhere else.","Whether a medicine is right for a particular patient is a decision for a licensed physician who knows the diagnosis and treatment history.","Personal importation rules are set by the destination country. For example, the US FDA generally does not allow personal importation of foreign versions of FDA-approved drugs, and mainland China has regulated nalfurafine as a Class II psychotropic since July 1, 2024.","We do not sell, quote prices for or ship any medicine."],
 h_next="Next steps",next="If you are considering treatment in Japan or an opinion from a Japanese specialist, start by gathering your medical records and treatment history. For questions about a medicine used in Japan, contact us on WeChat (Japanyao111) or by email at wenteng33333@gmail.com. This site provides information only; we do not sell medicines online or list prices.",
 nextlinks='<a href="/en/second-opinion-guide/">Japanese specialist second opinion guide →</a><a href="/en/">JapanMed AI in English →</a>',
 foot="JapanMed AI · Bunto Co., Ltd. (文腾株式会社)",footnote="Medical information for education and record preparation only. It does not replace diagnosis or treatment by your doctor.")
import os
for path,lang,T,L in [("zh-hant/japan-specific-medicines/index.html","zh-TW",HANT,HL),("en/japan-specific-medicines/index.html","en",EN,EL)]:
    os.makedirs(os.path.dirname(path),exist_ok=True); open(path,'w').write(build(lang,T,L))
# add hreflang + lang switch to zh-CN page
p='medicines/japan-specific/index.html';t=open(p).read()
t=t.replace(f'<link rel="canonical" href="{U}/medicines/japan-specific/">',f'<link rel="canonical" href="{U}/medicines/japan-specific/">'+alts(),1)
t=t.replace('<div class="crumb"><a href="/">首页</a> › <a href="/medicines/">日本新药与新疗法</a> › 日本特色药</div>','<div class="crumb"><a href="/">首页</a> › <a href="/medicines/">日本新药与新疗法</a> › 日本特色药</div><p class="langSwitch" style="font-size:14px"><a href="/zh-hant/japan-specific-medicines/">繁體中文</a> ｜ <a href="/en/japan-specific-medicines/">English</a></p>',1)
open(p,'w').write(t)
print("i18n built")
