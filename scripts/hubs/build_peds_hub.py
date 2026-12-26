import json, html, re, os
e = html.escape; U = "https://www.japanmedai.com"
# (area, guide_id, 中文名, 日文商品名, 英文通用名, 用于, 日本企业, 日本特色, 儿童处方占比)
D = [
("过敏与脱敏治疗","074","日本杉花粉舌下片","シダキュアスギ花粉舌下錠","Japanese cedar pollen extract","日本杉花粉症的舌下免疫治疗","鸟居药品","日本首个成人和儿童均可用的舌下片；只在日本获批","55%"),
("过敏与脱敏治疗","087","屋尘螨舌下片","ミティキュアダニ舌下錠","House dust mite extract","尘螨过敏性鼻炎的舌下免疫治疗","鸟居药品","2018年起儿童使用不设年龄限制","72%"),
("过敏与脱敏治疗","089","奥洛他定","アレロック顆粒・錠","Olopatadine hydrochloride","过敏性鼻炎、荨麻疹、皮肤瘙痒","协和麒麟（原研）","日本原研；颗粒剂可用于2岁以上","40%"),
("过敏与脱敏治疗","090","依匹斯汀眼药水","アレジオンLX点眼液0.1%","Epinastine hydrochloride","过敏性结膜炎","参天制药","日本开发的每天2次无防腐剂剂型","22%"),
("咳嗽、痰与哮喘","077","丙卡特罗","メプチン","Procaterol hydrochloride hydrate","哮喘、支气管炎的气道阻塞症状","大冢制药（原研）","日本原研；糖浆、干糖浆等儿童剂型","83%"),
("咳嗽、痰与哮喘","078","妥洛特罗贴剂","ホクナリンテープ","Tulobuterol","哮喘、支气管炎的气道阻塞症状","Viatris（日东电工共同开发）","1998年在日本首次上市的贴剂；半岁以上可用","31%"),
("咳嗽、痰与哮喘","079","替培啶","アスベリン","Tipepidine hibenzate","感冒、支气管炎引起的咳嗽","田边制药原研","日本原研非麻醉性止咳药；基本只在日本使用","71%"),
("咳嗽、痰与哮喘","080","普仑司特","オノンドライシロップ","Pranlukast hydrate","儿童哮喘、过敏性鼻炎","小野药品（原研）","1995年世界首个获批的白三烯受体拮抗剂","38%"),
("咳嗽、痰与哮喘","088","羧甲司坦","ムコダインシロップ","L-Carbocisteine","化痰；鼻窦炎排脓；渗出性中耳炎排液","杏林制药","日本说明书批准渗出性中耳炎排液","27%"),
("抗菌药（需医生判断）","075","托氟沙星小儿用","オゼックス細粒小児用15%","Tosufloxacin tosilate hydrate","其他药效果不佳的儿童肺炎、中耳炎","富士胶片富山化学（原研）","日本首个儿童用新喹诺酮；口服制剂仅日韩获批","83%"),
("抗菌药（需医生判断）","076","替比培南匹伏酯","オラペネム小児用細粒10%","Tebipenem pivoxil","其他药效果不佳的儿童肺炎、中耳炎、鼻窦炎","Meiji Seika Pharma","世界首个口服碳青霉烯；儿童剂型仅日本","99%"),
("抗菌药（需医生判断）","084","头孢妥仑匹酯","メイアクトMS小児用細粒10%","Cefditoren pivoxil","中耳炎、鼻窦炎、肺炎等","Meiji Seika Pharma（原研）","日本原研口服第三代头孢；2026年追加Pivoxil警示","41%"),
("抗菌药（需医生判断）","085","克拉霉素小儿用","クラリス錠50小児用・ドライシロップ","Clarithromycin","支原体、百日咳等感染","大正制药（创制）","克拉霉素由日本大正制药创制","32%"),
("抗菌药（需医生判断）","086","法罗培南","ファロムドライシロップ小児用10%","Faropenem sodium hydrate","皮肤、呼吸道、尿路、耳鼻感染等","マルホ（三得利创制）","日本唯一上市的口服青霉烯类","17%"),
("抗流感药","081","拉尼米韦","イナビル","Laninamivir octanoate hydrate","甲型、乙型流感的治疗和预防","第一三共（原研）","吸入一次完成治疗；仅日本获批","20%"),
("抗流感药","082","玛巴洛沙韦颗粒","ゾフルーザ顆粒2%分包","Baloxavir marboxil","甲型、乙型流感的治疗和预防","盐野义制药（原研）","2025年颗粒剂可用于体重不足20公斤儿童","16%"),
("皮肤","083","二氟米拉斯特","モイゼルト軟膏","Difamilast","特应性皮炎","大冢制药（原研）","日本原研外用PDE4抑制剂；仅日本获批","44%"),
("皮肤","098","肝素类似物质","ヒルドイド","Heparinoid","皮脂缺乏症等的保湿治疗","マルホ","在日本作为医保处方保湿剂广泛用于婴幼儿","23%"),
("皮肤","099","他克莫司软膏小儿用","プロトピック軟膏0.03%小児用","Tacrolimus hydrate","2岁以上儿童特应性皮炎","マルホ（藤泽药品发现成分）","成分由藤泽药品1984年发现；2026年讨论放宽到6个月以上","14%"),
("消化与营养","091","宫入菌","ミヤBM","Clostridium butyricum MIYAIRI","肠道菌群异常引起的症状","宫入菌制药","日本1968年获批的酪酸菌制剂；可与抗生素同服","5%"),
("消化与营养","092","耐性乳酸菌","ビオフェルミンR","Antibiotics-resistant lactic acid bacteria","服用抗生素时的肠道菌群紊乱","ビオフェルミン制药","专门配合抗生素疗程的耐性乳酸菌处方药","33%"),
("消化与营养","093","多潘立酮栓","ナウゼリン坐剤","Domperidone","儿童呕吐、恶心、食欲不振","协和麒麟","儿童规格止吐栓剂","79%"),
("消化与营养","094","婴幼儿成分营养剂","エレンタールP乳幼児用配合内用剤","Elemental diet for infants","消化吸收障碍等的营养管理","EA Pharma","日本首个成分营养剂的婴幼儿专用型；作为药品管理","87%"),
("发热、惊厥与睡眠","095","地西泮栓","ダイアップ坐剤","Diazepam","热性惊厥的复发预防","高田制药","日本儿科特有的发热时栓剂预防用法；管制精神药品","77%"),
("发热、惊厥与睡眠","096","对乙酰氨基酚栓","アンヒバ坐剤小児用","Acetaminophen","儿童退热和止痛","Viatris","日本儿科最常用的退烧栓剂之一","92%"),
("发热、惊厥与睡眠","097","褪黑素颗粒","メラトベル顆粒小児用0.2%","Melatonin","神经发育障碍伴随的入睡困难","诺贝尔制药","日本首个医用褪黑素；2025年中国获批","80%"),
("新生儿、泌尿与代谢","100","去氨加压素口腔崩解片","ミニリンメルトOD錠","Desmopressin acetate hydrate","夜尿症","辉凌制药","日本首个口服去氨加压素制剂","60%"),
("新生儿、泌尿与代谢","101","维生素K2糖浆","ケイツーシロップ0.2%","Menatetrenone","新生儿和婴儿维生素K缺乏性出血症的预防","卫材","日本新生儿以口服维生素K2预防为主","—"),
("新生儿、泌尿与代谢","102","溶性焦磷酸铁糖浆","インクレミンシロップ5%","Ferric pyrophosphate, soluble","缺铁性贫血","Alfresa Pharma","日本长期使用的儿童铁剂糖浆","32%"),
("新生儿、泌尿与代谢","103","沙丙蝶呤","ビオプテン顆粒","Sapropterin hydrochloride","BH4缺乏症、BH4反应性苯丙酮尿症","第一三共集团（三得利开发）","日本1992年获批，早于美国","32%"),
]
AREAS = ["过敏与脱敏治疗","咳嗽、痰与哮喘","抗菌药（需医生判断）","抗流感药","皮肤","消化与营养","发热、惊厥与睡眠","新生儿、泌尿与代谢"]
N = len(D)
# zh-Hant: (area, 中文名, 用途, 企業, 日本特色)
HANT = [
("過敏與減敏治療","日本杉花粉舌下錠","日本杉花粉症的舌下免疫療法","鳥居藥品","日本首款成人與兒童皆可使用的舌下錠；僅日本核准"),
("過敏與減敏治療","塵蟎舌下錠","塵蟎過敏性鼻炎的舌下免疫療法","鳥居藥品","2018年起兒童使用不設年齡限制"),
("過敏與減敏治療","Olopatadine","過敏性鼻炎、蕁麻疹、皮膚搔癢","協和麒麟（原廠）","日本原廠研發；顆粒劑可用於2歲以上"),
("過敏與減敏治療","Epinastine眼藥水","過敏性結膜炎","參天製藥","日本開發的每日2次、不含防腐劑劑型"),
("咳嗽、痰與氣喘","Procaterol","氣喘、支氣管炎的呼吸道阻塞症狀","大塚製藥（原廠）","日本原廠研發；糖漿、乾糖漿等兒童劑型"),
("咳嗽、痰與氣喘","Tulobuterol貼片","氣喘、支氣管炎的呼吸道阻塞症狀","Viatris（日東電工共同開發）","1998年在日本率先上市的貼片；半歲以上可用"),
("咳嗽、痰與氣喘","Tipepidine","感冒、支氣管炎引起的咳嗽","田邊製藥原廠","日本原廠非麻醉性止咳藥；基本上只在日本使用"),
("咳嗽、痰與氣喘","Pranlukast","兒童氣喘、過敏性鼻炎","小野藥品（原廠）","1995年全球第一款核准的白三烯受體拮抗劑"),
("咳嗽、痰與氣喘","Carbocisteine","化痰；鼻竇炎排膿；滲出性中耳炎排液","杏林製藥","日本仿單核准用於滲出性中耳炎排液"),
("抗生素（須由醫師判斷）","兒童用Tosufloxacin","其他藥物效果不佳的兒童肺炎、中耳炎","富士軟片富山化學（原廠）","日本首款兒童用新一代奎諾酮；口服劑型僅日韓核准"),
("抗生素（須由醫師判斷）","Tebipenem pivoxil","其他藥物效果不佳的兒童肺炎、中耳炎、鼻竇炎","Meiji Seika Pharma","全球首款口服碳青黴烯；兒童劑型僅日本"),
("抗生素（須由醫師判斷）","Cefditoren pivoxil","中耳炎、鼻竇炎、肺炎等","Meiji Seika Pharma（原廠）","日本原廠口服第三代頭孢；2026年追加Pivoxil警示"),
("抗生素（須由醫師判斷）","兒童用Clarithromycin","黴漿菌、百日咳等感染","大正製藥（原創）","Clarithromycin由日本大正製藥原創"),
("抗生素（須由醫師判斷）","Faropenem","皮膚、呼吸道、泌尿道、耳鼻感染等","Maruho（三得利原創）","日本唯一上市的口服Penem類抗生素"),
("抗流感藥","Laninamivir","A型、B型流感的治療與預防","第一三共（原廠）","吸入一次即完成治療；僅日本核准"),
("抗流感藥","Baloxavir顆粒","A型、B型流感的治療與預防","鹽野義製藥（原廠）","2025年顆粒劑可用於體重未滿20公斤的兒童"),
("皮膚","Difamilast","異位性皮膚炎","大塚製藥（原廠）","日本原廠外用PDE4抑制劑；僅日本核准"),
("皮膚","類肝素（Heparinoid）","皮脂缺乏症等的保濕治療","Maruho","在日本作為健保處方保濕劑，廣泛用於嬰幼兒"),
("皮膚","兒童用Tacrolimus軟膏","2歲以上兒童異位性皮膚炎","Maruho（藤澤藥品發現成分）","成分由藤澤藥品於1984年發現；2026年討論放寬至6個月以上"),
("消化與營養","宮入菌（酪酸菌）","腸道菌叢異常引起的症狀","宮入菌製藥","日本1968年核准的酪酸菌製劑；可與抗生素併用"),
("消化與營養","耐性乳酸菌","服用抗生素時的腸道菌叢紊亂","Biofermin製藥","專為搭配抗生素療程設計的耐性乳酸菌處方藥"),
("消化與營養","Domperidone栓劑","兒童嘔吐、噁心、食慾不振","協和麒麟","兒童規格的止吐栓劑"),
("消化與營養","嬰幼兒元素配方營養劑","消化吸收障礙等的營養管理","EA Pharma","日本第一款元素配方營養劑的嬰幼兒專用型；以藥品管理"),
("發燒、熱痙攣與睡眠","Diazepam栓劑","熱性痙攣的復發預防","高田製藥","日本兒科特有的發燒時栓劑預防用法；管制藥品"),
("發燒、熱痙攣與睡眠","乙醯胺酚栓劑","兒童退燒與止痛","Viatris","日本兒科最常用的退燒栓劑之一"),
("發燒、熱痙攣與睡眠","褪黑激素顆粒","神經發展障礙伴隨的入睡困難","Nobelpharma","日本首款醫療用褪黑激素；2025年中國大陸核准"),
("新生兒、泌尿與代謝","Desmopressin口溶錠","夜尿症","輝凌（Ferring）","日本首款口服Desmopressin製劑"),
("新生兒、泌尿與代謝","維生素K2糖漿","新生兒與嬰兒維生素K缺乏性出血的預防","衛采","日本新生兒以口服維生素K2預防為主"),
("新生兒、泌尿與代謝","可溶性焦磷酸鐵糖漿","缺鐵性貧血","Alfresa Pharma","日本長期使用的兒童鐵劑糖漿"),
("新生兒、泌尿與代謝","Sapropterin","BH4缺乏症、BH4反應性苯酮尿症","第一三共集團（三得利開發）","日本1992年核准，早於美國"),
]
AREAS_H = ["過敏與減敏治療","咳嗽、痰與氣喘","抗生素（須由醫師判斷）","抗流感藥","皮膚","消化與營養","發燒、熱痙攣與睡眠","新生兒、泌尿與代謝"]
EN = [
("Allergy & immunotherapy","Japanese cedar pollen SLIT tablet","Sublingual immunotherapy for Japanese cedar pollinosis","Torii Pharmaceutical","Japan's first SLIT tablet for adults and children; approved only in Japan"),
("Allergy & immunotherapy","House dust mite SLIT tablet","Sublingual immunotherapy for dust mite allergic rhinitis","Torii Pharmaceutical","No lower age limit for children since 2018"),
("Allergy & immunotherapy","Olopatadine","Allergic rhinitis, hives, itchy skin","Kyowa Kirin (originator)","Discovered in Japan; granules for children aged 2+"),
("Allergy & immunotherapy","Epinastine eye drops","Allergic conjunctivitis","Santen","Twice-daily, preservative-free strength developed in Japan"),
("Cough, mucus & asthma","Procaterol","Airway obstruction in asthma and bronchitis","Otsuka (originator)","Discovered in Japan; syrup and dry-syrup forms for children"),
("Cough, mucus & asthma","Tulobuterol patch","Airway obstruction in asthma and bronchitis","Viatris (co-developed with Nitto Denko)","Patch first launched in Japan in 1998; from 6 months of age"),
("Cough, mucus & asthma","Tipepidine","Cough from colds and bronchitis","Tanabe (originator)","Japanese non-opioid cough medicine; used almost only in Japan"),
("Cough, mucus & asthma","Pranlukast","Childhood asthma, allergic rhinitis","Ono Pharmaceutical (originator)","World's first leukotriene receptor antagonist (1995)"),
("Cough, mucus & asthma","Carbocisteine","Mucus clearance; sinusitis; otitis media with effusion","Kyorin","Japanese label includes drainage in otitis media with effusion"),
("Antibiotics (doctor's decision)","Tosufloxacin for children","Pediatric pneumonia and ear infection when other drugs fail","Fujifilm Toyama Chemical (originator)","Japan's first pediatric fluoroquinolone; oral form approved only in Japan and Korea"),
("Antibiotics (doctor's decision)","Tebipenem pivoxil","Pediatric pneumonia, ear and sinus infection when other drugs fail","Meiji Seika Pharma","World's first oral carbapenem; pediatric form only in Japan"),
("Antibiotics (doctor's decision)","Cefditoren pivoxil","Ear, sinus and lung infections","Meiji Seika Pharma (originator)","Japanese oral 3rd-gen cephalosporin; pivoxil warning updated 2026"),
("Antibiotics (doctor's decision)","Clarithromycin for children","Mycoplasma, whooping cough and other infections","Taisho (discoverer)","Clarithromycin was discovered by Taisho in Japan"),
("Antibiotics (doctor's decision)","Faropenem","Skin, respiratory, urinary and ENT infections","Maruho (discovered by Suntory)","The only oral penem antibiotic marketed in Japan"),
("Influenza","Laninamivir","Treatment and prevention of influenza A and B","Daiichi Sankyo (originator)","One inhalation completes treatment; approved only in Japan"),
("Influenza","Baloxavir granules","Treatment and prevention of influenza A and B","Shionogi (originator)","2025 granules for children under 20 kg"),
("Skin","Difamilast","Atopic dermatitis","Otsuka (originator)","Japanese topical PDE4 inhibitor; approved only in Japan"),
("Skin","Heparinoid","Moisturizing treatment for dry skin conditions","Maruho","Widely prescribed under Japanese insurance as a moisturizer for infants"),
("Skin","Tacrolimus ointment for children","Atopic dermatitis in children aged 2+","Maruho (molecule discovered by Fujisawa)","Molecule found by Fujisawa in 1984; lowering the age limit to 6 months discussed in 2026"),
("Digestion & nutrition","Clostridium butyricum MIYAIRI","Symptoms from disturbed gut flora","Miyarisan Pharmaceutical","Butyric-acid bacteria approved in Japan in 1968; can be taken with antibiotics"),
("Digestion & nutrition","Antibiotic-resistant lactic acid bacteria","Gut-flora upset during antibiotic treatment","Biofermin Pharmaceutical","Prescription probiotic designed to be taken with antibiotics"),
("Digestion & nutrition","Domperidone suppository","Vomiting, nausea and poor appetite in children","Kyowa Kirin","Child-strength anti-nausea suppositories"),
("Digestion & nutrition","Elemental diet for infants","Nutrition when digestion or absorption is impaired","EA Pharma","Infant version of Japan's first elemental diet; regulated as a drug"),
("Fever, seizures & sleep","Diazepam suppository","Preventing recurrence of febrile seizures","Takada Pharmaceutical","Japan-specific practice of suppository use during fever; controlled substance"),
("Fever, seizures & sleep","Acetaminophen suppository","Fever and pain relief in children","Viatris","One of the most-used fever suppositories in Japanese pediatrics"),
("Fever, seizures & sleep","Melatonin granules","Sleep-onset difficulty in neurodevelopmental disorders","Nobelpharma","Japan's first prescription melatonin; approved in China in 2025"),
("Newborn, urology & metabolic","Desmopressin orally disintegrating tablet","Bedwetting (nocturnal enuresis)","Ferring","Japan's first oral desmopressin product"),
("Newborn, urology & metabolic","Vitamin K2 syrup","Preventing vitamin K deficiency bleeding in newborns and infants","Eisai","Japanese newborns receive oral vitamin K2 rather than an injection"),
("Newborn, urology & metabolic","Soluble ferric pyrophosphate syrup","Iron-deficiency anemia","Alfresa Pharma","Long-standing Japanese iron syrup for children"),
("Newborn, urology & metabolic","Sapropterin","BH4 deficiency and BH4-responsive PKU","Daiichi Sankyo group (developed by Suntory)","Approved in Japan in 1992, before the US"),
]
AREAS_E = ["Allergy & immunotherapy","Cough, mucus & asthma","Antibiotics (doctor's decision)","Influenza","Skin","Digestion & nutrition","Fever, seizures & sleep","Newborn, urology & metabolic"]
assert len(HANT) == len(EN) == N == 30
for x, y, z in zip(D, HANT, EN):
    assert AREAS.index(x[0]) == AREAS_H.index(y[0]) == AREAS_E.index(z[0])

ALT = {"zh-CN": U+"/medicines/japan-pediatric/", "zh-TW": U+"/zh-hant/japan-pediatric-medicines/", "en": U+"/en/japan-pediatric-medicines/"}
def alts(): return "".join(f'<link rel="alternate" hreflang="{k}" href="{v}">' for k, v in ALT.items())+f'<link rel="alternate" hreflang="x-default" href="{ALT["zh-CN"]}">'
CSS = '<style>main.article{max-width:1120px;margin:0 auto;padding:36px 20px 70px;box-sizing:border-box}.article p,.article li{line-height:1.85}.panel{padding:22px;border:1px solid #d7e6f2;border-radius:16px;background:#fbfdff;margin:20px 0}.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}.grid a{display:block;padding:14px 16px;border:1px solid #dbe7f2;border-radius:12px;text-decoration:none;color:inherit}.tbl{overflow-x:auto;margin-bottom:18px}table{border-collapse:collapse;width:100%;font-size:15px}th,td{border:1px solid #dbe7f2;padding:10px;text-align:left;vertical-align:top}th{background:#f4f8fb}.langSwitch{font-size:14px}@media(max-width:700px){.grid{grid-template-columns:1fr}}</style>'

L_CN = dict(htmllang="zh-CN", inlang="zh-CN", locale="zh_CN", pub="JapanMed AI｜文腾株式会社", home="/", tag="日本医疗知识与预约协调服务平台",
 nav='<a href="/">首页</a><a href="/medicines/">日本新药与新疗法</a><a href="/medicines/japan-specific/">日本特色药</a>',
 crumb='<a href="/">首页</a> › <a href="/medicines/">日本新药与新疗法</a> › 日本儿童常用药',
 switch='<a href="/zh-hant/japan-pediatric-medicines/">繁體中文</a> ｜ <a href="/en/japan-pediatric-medicines/">English</a>',
 title="日本儿科常用、具有日本特色的30款儿童药一览",
 desc="汇总30款日本儿科常用、具有日本特色的儿童药，按过敏、咳嗽哮喘、抗菌药、抗流感药、皮肤、消化营养、发热惊厥睡眠、新生儿与代谢分类，列出日文商品名、通用名、日本企业、日本特色和日本医保处方中14岁以下儿童所占比例。仅为医学知识整理，不构成购买或用药建议。",
 lead=f"这里整理了{N}款日本儿科常开、并且具有日本特色的儿童药：有的是日本原研，有的只在日本获批，有的则是日本独有的儿童剂型或用法。每一款都列出日文商品名、通用名、日本企业、日本特色，以及按日本厚生劳动省第11回NDB开放数据（2024年度医保处方）计算的14岁以下儿童处方占比。核对日期为2026年12月26日。",
 h_what="收录标准与数据说明",
 what='<p>本页收录的药品，需要同时满足“日本儿科常用”和“具有日本特色”两个条件：</p><ul><li><b>日本儿科常用</b>：在日本医保处方中，14岁以下儿童的处方额占有一定比例，或者是儿科领域的标准用药。</li><li><b>具有日本特色</b>：日本原研、全球首先或只在日本获批，或者是日本独有的儿童剂型、适应症和用法（如儿童栓剂、渗出性中耳炎排液、新生儿口服维生素K2）。</li></ul><p>儿童处方占比＝该成分在2024年度（2024年4月至2025年3月）日本医保处方中，0至14岁的处方额÷全部年龄的处方额，不含公费医疗处方，数据来源为厚生劳动省第11回NDB开放数据。注射剂和只在住院中使用的药物未收录。</p>',
 h_list="药品一览", cols=["药品（日文商品名／中文名／通用名）","用于","日本企业","日本特色","儿童处方占比","详细页"], det="详细解读 →",
 note="儿童处方占比为按成分合计的处方额比例，反映的是“日本医保处方中有多少用在了儿童身上”，不代表疗效或推荐程度。维生素K2糖浆的新生儿预防多在分娩住院期间给予，NDB比例不具参考意义，以“—”表示。",
 h_warn="阅读前请注意", warn=["这些页面只介绍日本的批准状态、日本说明书和公开的临床资料，不代表这些药品在其他国家可以购买、使用或携带入境。","儿童用药的剂量必须按年龄和体重由医生决定，本站不提供任何剂量建议。","抗菌药、抗流感药只在医生判断确有必要时使用；地西泮栓剂属于管制精神药品。","本站不提供药品价格、代购或邮寄服务。"],
 h_next="下一步", next="如果孩子有慢性病或罕见病，正在考虑听取日本专科医生的意见，可以先整理病历、检查结果和用药记录。 对日本用药还有疑问，可以添加微信 Japanyao111 或发邮件至 wenteng33333@gmail.com 咨询。本站只提供药品信息，不在线销售药品，也不标示价格。",
 nextlinks='<a href="/second-opinion/">了解日本专家第二意见 →</a><a href="/medicines/japan-specific/">日本特色药：日本首批或日本独有适应症的药品 →</a>',
 foot="JapanMed AI · 文腾株式会社 Bunto Co., Ltd.", footnote="医疗信息用于教育与资料整理，不替代医生诊断和治疗。", kicker="JAPANESE PEDIATRIC MEDICINES")
L_HANT = dict(htmllang="zh-Hant-TW", inlang="zh-Hant", locale="zh_TW", pub="JapanMed AI｜文騰株式會社", home="/zh-hant/", tag="日本醫療知識與預約協調服務平台",
 nav='<a href="/zh-hant/">首頁</a><a href="/zh-hant/japan-specific-medicines/">日本特色藥</a><a href="/zh-hant/second-opinion-guide/">第二意見指南</a>',
 crumb='<a href="/zh-hant/">首頁</a> › 日本兒童常用藥',
 switch='<a href="/medicines/japan-pediatric/">简体中文</a> ｜ <a href="/en/japan-pediatric-medicines/">English</a>',
 title="日本小兒科常用、具日本特色的30款兒童用藥一覽",
 desc="整理30款日本小兒科常開、具有日本特色的兒童用藥，依過敏、咳嗽氣喘、抗生素、抗流感藥、皮膚、消化營養、發燒熱痙攣睡眠、新生兒與代謝分類，列出日文商品名、學名、日本廠商、日本特色，以及日本健保處方中14歲以下兒童所占比例。僅為醫學知識整理，不構成購買或用藥建議。",
 lead=f"這裡整理了{N}款日本小兒科常開、而且具有日本特色的兒童用藥：有的是日本原廠研發，有的只在日本核准，有的則是日本獨有的兒童劑型或用法。每一款都列出日文商品名、學名、日本廠商、日本特色，以及依日本厚生勞動省第11回NDB開放資料（2024年度健保處方）計算的14歲以下兒童處方占比。資料核對日期為2026年12月26日。",
 h_what="收錄標準與資料說明",
 what='<p>本頁收錄的藥品，須同時符合「日本小兒科常用」與「具有日本特色」兩項條件：</p><ul><li><b>日本小兒科常用</b>：在日本健保處方中，14歲以下兒童的處方金額占有一定比例，或屬於兒科的標準用藥。</li><li><b>具有日本特色</b>：日本原廠研發、全球率先或只在日本核准，或是日本獨有的兒童劑型、適應症與用法（例如兒童栓劑、滲出性中耳炎排液、新生兒口服維生素K2）。</li></ul><p>兒童處方占比＝該成分在2024年度（2024年4月至2025年3月）日本健保處方中，0至14歲的處方金額÷所有年齡的處方金額，不含公費醫療處方，資料來源為厚生勞動省第11回NDB開放資料。注射劑與僅限住院使用的藥物未收錄。</p>',
 h_list="藥品一覽", cols=["藥品（日文商品名／中文／學名）","適用於","日本廠商","日本特色","兒童處方占比","詳細說明"], det="詳細解讀（簡體中文）→",
 note="兒童處方占比為依成分合計的處方金額比例，代表「日本健保處方中有多少用在兒童身上」，不代表療效或推薦程度。維生素K2糖漿的新生兒預防多在生產住院期間給予，NDB比例不具參考意義，以「—」表示。",
 h_warn="閱讀前請注意", warn=["本頁僅介紹日本的核准狀態、日本仿單與公開臨床資料，不代表這些藥品在其他國家或地區可以購買、使用或攜帶入境。","兒童用藥劑量必須依年齡與體重由醫師決定，本站不提供任何劑量建議。","抗生素、抗流感藥只在醫師判斷確有必要時使用；Diazepam栓劑屬於管制藥品。","本站不提供藥品價格、代購或寄送服務。"],
 h_next="下一步", next="如果孩子有慢性病或罕見疾病，正在考慮聽取日本專科醫師的意見，可以先整理病歷、檢查報告與用藥紀錄。 對日本用藥還有疑問，可以加微信 Japanyao111 或寄電子郵件至 wenteng33333@gmail.com 詢問。本站只提供藥品資訊，不在線上販售藥品，也不標示價格。",
 nextlinks='<a href="/zh-hant/second-opinion-guide/">日本專家第二意見指南 →</a><a href="/zh-hant/japan-specific-medicines/">日本特色藥一覽 →</a>',
 foot="JapanMed AI · 文騰株式會社 Bunto Co., Ltd.", footnote="網站內容用於醫療資訊整理與健康教育，不替代醫師的診斷與治療。", kicker="JAPANESE PEDIATRIC MEDICINES")
L_EN = dict(htmllang="en", inlang="en", locale="en_US", pub="JapanMed AI | Bunto Co., Ltd.", home="/en/", tag="Japanese specialist decision support",
 nav='<a href="/en/">Home</a><a href="/en/japan-specific-medicines/">Japan-specific medicines</a><a href="/en/second-opinion-guide/">Second opinion guide</a>',
 crumb='<a href="/en/">Home</a> › Japanese pediatric medicines',
 switch='<a href="/medicines/japan-pediatric/">简体中文</a> | <a href="/zh-hant/japan-pediatric-medicines/">繁體中文</a>',
 title="30 Children's Medicines Commonly Prescribed in Japan — and What Makes Them Japanese",
 desc="A reference list of 30 children's medicines that Japanese pediatricians commonly prescribe and that are distinctive to Japan, grouped by allergy, cough and asthma, antibiotics, influenza, skin, digestion and nutrition, fever and sleep, and newborn and metabolic care. Each entry lists the Japanese brand, generic name, company, what is distinctive about it, and the share of Japanese insurance prescriptions written for children under 15. Information only — not dosing or purchasing advice.",
 lead=f"This page lists {N} medicines that Japanese pediatricians prescribe often and that are distinctive to Japan: some were discovered by Japanese companies, some are approved only in Japan, and others are child-specific forms or uses found mainly in Japan. For each one you will find the Japanese brand name, generic name, company, what makes it distinctive, and the share of its Japanese insurance prescriptions written for children aged 0–14, calculated from the Ministry of Health's 11th NDB Open Data (fiscal 2024). Checked on December 26, 2026.",
 h_what="How we chose these medicines",
 what='<p>Each medicine meets two tests:</p><ul><li><b>Commonly used in Japanese pediatrics</b> — children account for a meaningful share of its Japanese insurance prescriptions, or it is a standard pediatric treatment.</li><li><b>Distinctive to Japan</b> — discovered in Japan, approved first or only in Japan, or a child-specific form, indication or practice found mainly in Japan (for example fever suppositories, drainage of middle-ear fluid, or oral vitamin K2 for newborns).</li></ul><p>Pediatric share = prescription value for ages 0–14 ÷ prescription value for all ages, for the active ingredient, in Japanese insurance claims from April 2024 to March 2025 (public-expense claims excluded), from the 11th NDB Open Data. Injectables and hospital-only medicines are not included.</p>',
 h_list="The list", cols=["Medicine (Japanese brand / common name / generic)","Used for","Company in Japan","What is distinctive","Pediatric share","Details"], det="Read more (Chinese) →",
 note="Pediatric share describes how much of the drug's Japanese insurance prescribing goes to children. It is not a measure of effectiveness or a recommendation. Newborn vitamin K2 prophylaxis is usually given during the birth stay, so its NDB share is not meaningful and is shown as “—”.",
 h_warn="Before you read on", warn=["These pages describe Japanese approval status, Japanese package inserts and published clinical data. They do not mean a medicine can be bought, used or carried into another country.","Children's doses depend on age and weight and must be set by a doctor. We do not give dosing advice.","Antibiotics and influenza drugs should be used only when a doctor decides they are needed; diazepam suppositories are a controlled substance.","We do not sell, quote prices for or ship any medicine."],
 h_next="Next steps", next="If your child has a chronic or rare condition and you are considering an opinion from a Japanese specialist, start by gathering medical records, test results and a medication history. For questions about a medicine used in Japan, contact us on WeChat (Japanyao111) or by email at wenteng33333@gmail.com. This site provides information only; we do not sell medicines online or list prices.",
 nextlinks='<a href="/en/second-opinion-guide/">Japanese specialist second opinion guide →</a><a href="/en/japan-specific-medicines/">Japan-specific medicines →</a>',
 foot="JapanMed AI · Bunto Co., Ltd. (文腾株式会社)", footnote="Medical information for education and record preparation only. It does not replace diagnosis or treatment by your doctor.", kicker="JAPANESE PEDIATRIC MEDICINES")

def build(lang, L, T, areas):
    url = ALT[lang]
    items = []
    for i, (d, t) in enumerate(zip(D, T)):
        it = {"@type": "Drug", "name": d[3], "nonProprietaryName": d[4], "alternateName": t[0], "url": U+f"/guide/{d[1]}/"}
        items.append({"@type": "ListItem", "position": i+1, "url": it["url"], "item": it})
    ldj = {"@context": "https://schema.org", "@type": "CollectionPage", "name": L["title"], "description": L["desc"], "url": url, "inLanguage": L["inlang"], "datePublished": "2026-12-26", "dateModified": "2026-12-26", "publisher": {"@type": "Organization", "name": L["pub"], "url": U+"/"}, "mainEntity": {"@type": "ItemList", "numberOfItems": N, "itemListElement": items}}
    secs = ""
    for a in areas:
        rows = ""
        for d, t in zip(D, T):
            if t[-1] != a: continue
            rows += f'<tr><td><b>{e(d[3])}</b><br><small>{e(t[0])} / {e(d[4])}</small></td><td>{e(t[1])}</td><td>{e(t[2])}</td><td>{e(t[3])}</td><td>{e(d[8])}</td><td><a href="/guide/{d[1]}/">{L["det"]}</a></td></tr>'
        secs += f'<h3>{e(a)}</h3><div class="tbl"><table><thead><tr>'+"".join(f'<th>{e(h)}</th>' for h in L["cols"])+f'</tr></thead><tbody>{rows}</tbody></table></div>'
    return (f'<!doctype html><html lang="{L["htmllang"]}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(L["title"])}｜JapanMed AI</title><meta name="description" content="{e(L["desc"])}"><meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large"><link rel="canonical" href="{url}">{alts()}<meta property="og:type" content="website"><meta property="og:site_name" content="JapanMed AI"><meta property="og:title" content="{e(L["title"])}"><meta property="og:description" content="{e(L["desc"])}"><meta property="og:url" content="{url}"><meta property="og:locale" content="{L["locale"]}"><meta name="twitter:card" content="summary"><link rel="stylesheet" href="/assets/jmai.css">{CSS}<script type="application/ld+json">{json.dumps(ldj, ensure_ascii=False)}</script></head><body>'
        f'<div class="top"><div class="wrap nav navHome"><a class="brand" href="{L["home"]}">JapanMed AI<small>{e(L["tag"])}</small></a><nav class="navMenu">{L["nav"]}</nav></div></div>'
        f'<main class="article"><div class="crumb">{L["crumb"]}</div><p class="langSwitch">{L["switch"]}</p><article><header><span class="kicker">{L["kicker"]}</span><h1>{e(L["title"])}</h1><p class="lead">{L["lead"]}</p></header>'
        f'<section class="panel"><h2>{L["h_what"]}</h2>{L["what"]}</section>'
        f'<section class="panel"><h2>{L["h_list"]}</h2>{secs}<p><small>{L["note"]}</small></p></section>'
        f'<section class="panel"><h2>{L["h_warn"]}</h2><ul>{"".join(f"<li>{x}</li>" for x in L["warn"])}</ul></section>'
        f'<section class="panel"><h2>{L["h_next"]}</h2><p>{L["next"]}</p><div class="grid">{L["nextlinks"]}</div></section></article></main>'
        f'<footer class="footer"><div class="wrap"><span class="footerBrand">{L["foot"]}</span><br>{L["footnote"]}</div></footer><script src="/assets/jmai-analytics.js"></script></body></html>')

CN = [(d[2], d[5], d[6], d[7], d[0]) for d in D]
HT = [(h[1], h[2], h[3], h[4], h[0]) for h in HANT]
ET = [(x[1], x[2], x[3], x[4], x[0]) for x in EN]
for path, lang, L, T, A in [("medicines/japan-pediatric/index.html", "zh-CN", L_CN, CN, AREAS), ("zh-hant/japan-pediatric-medicines/index.html", "zh-TW", L_HANT, HT, AREAS_H), ("en/japan-pediatric-medicines/index.html", "en", L_EN, ET, AREAS_E)]:
    os.makedirs(os.path.dirname(path), exist_ok=True); open(path, "w").write(build(lang, L, T, A))

lines = [f"- {d[2]}（{d[3]} / {d[4]}，{d[6]}）：{d[5]}；{d[7]}；2024年度日本医保处方中14岁以下儿童占比 {d[8]}：{U}/guide/{d[1]}/" for d in D]
block = ("## 日本儿童常用药 / Japanese pediatric medicines (verified 2026-12-26)\n\n"
 "Children's medicines commonly prescribed in Japan and distinctive to Japan (Japanese-discovered, Japan-first/only, or Japan-specific pediatric forms or uses). Pediatric share = ages 0-14 prescription value / all ages, 11th NDB Open Data (FY2024, public-expense claims excluded). Regulatory and educational information only; no dosing, supply or purchase guidance.\n\n"
 f"- 专题页 / Hub（{N}款）: {U}/medicines/japan-pediatric/ ｜ 繁體: {U}/zh-hant/japan-pediatric-medicines/ ｜ English: {U}/en/japan-pediatric-medicines/\n" + "\n".join(lines) + "\n\n")
for p in ["llms.txt", "medicines/llms.txt"]:
    t = open(p).read()
    if "## 日本儿童常用药 / Japanese pediatric medicines" in t:
        t = re.sub(r"## 日本儿童常用药 / Japanese pediatric medicines.*?\n\n(?=## |<!--)", block, t, count=1, flags=re.S)
    else:
        m = re.search(r"## 日本特色药 / Japan-specific medicines.*?\n\n(?=## |<!--)", t, flags=re.S)
        assert m, p
        t = t[:m.end()] + block + t[m.end():]
    open(p, "w").write(t)
print("peds hub built", N)
