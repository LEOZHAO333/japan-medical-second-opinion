# -*- coding: utf-8 -*-
# Content for /global/ hub + 4 region pages, in zh-CN (cn), zh-Hant Taiwan usage (ht), English (en).
WECHAT = "Japanyao111"
MAIL = "wenteng33333@gmail.com"

# Shared topic links to existing site pages: key -> (url, cn, ht, en)
L = {
 "hbv": ("/medicines/051/", "日本乙肝新药Hibsago（bepirovirsen）：HBsAg转阴不等于病毒彻底清除", "日本B肝新藥Hibsago（bepirovirsen）：HBsAg轉陰不等於病毒完全清除", "Hibsago (bepirovirsen) for hepatitis B in Japan: what HBsAg loss does and does not mean"),
 "liver": ("/second-opinion/topics/liver-cancer-reserve-function/", "肝癌第二意见为什么要看肝功能储备", "肝癌第二意見為什麼要看肝功能儲備", "Liver cancer second opinions: why liver reserve matters"),
 "gastric": ("/second-opinion/topics/gastric-cancer-post-surgery-stage-review/", "胃癌术后分期与治疗建议不一致时，第二意见需要哪些证据", "胃癌術後分期與治療建議不一致時，第二意見需要哪些證據", "Gastric cancer: when post-surgery staging and advice disagree"),
 "checkup": ("/checkup/", "日本精密体检与二次会诊：申请、资料与医院", "日本精密健檢與第二意見：申請、資料與醫院", "Precision health checkups in Japan"),
 "npc": ("/bnct/051/", "鼻咽癌复发后出现颅底骨破坏，评估BNCT为什么要重新看颅底MRI", "鼻咽癌復發後出現顱底骨破壞，評估BNCT為什麼要重新看顱底MRI", "Recurrent nasopharyngeal cancer with skull-base erosion: BNCT assessment"),
 "hn": ("/guide/047/", "日本BNCT与质子、重离子治疗有什么区别？复发头颈癌如何选择", "日本BNCT與質子、重粒子治療有什麼不同？復發頭頸癌如何選擇", "BNCT vs proton and carbon-ion therapy for recurrent head and neck cancer"),
 "dm": ("/guide/070/", "2型糖尿病的新机制口服药：日本ツイミーグ（Imeglimin）", "第2型糖尿病的新機轉口服藥：日本ツイミーグ（Imeglimin）", "Imeglimin (Twymeeg), a Japanese oral drug for type 2 diabetes"),
 "dmn": ("/guide/069/", "糖尿病手脚麻木刺痛：日本キネダック（Epalrestat）", "糖尿病手腳麻木刺痛：日本キネダック（Epalrestat）", "Epalrestat (Kinedak) for diabetic neuropathy"),
 "myopia": ("/guide/059/", "日本儿童近视低浓度阿托品是什么？与欧美近视药物有什么区别", "日本兒童近視低濃度阿托平是什麼？與歐美近視藥物有何不同", "Low-dose atropine for childhood myopia in Japan"),
 "lung": ("/guide/016/", "肺癌靶向药耐药后，为什么不能直接换另一种靶向药", "肺癌標靶藥抗藥後，為什麼不能直接換另一種標靶藥", "Lung cancer: why you can't simply switch targeted drugs after resistance"),
 "peds": ("/medicines/japan-pediatric/", "日本儿科常用、具有日本特色的30款儿童药", "日本小兒科常用、具日本特色的30款兒童用藥", "30 children's medicines commonly prescribed in Japan"),
 "specific": ("/medicines/japan-specific/", "日本特色药：日本首批或日本独有适应症的药品", "日本特色藥：在日本全球首度核准或日本獨有適應症的藥品", "Japan-specific medicines: approved first or only in Japan"),
 "check": ("/medicines/indication-check/", "日本新药适应证怎么核对", "日本新藥適應症怎麼核對", "How to check a Japanese drug's approved indication"),
}
# Localised versions of some hubs exist; use them for ht/en where available
LOC = {
 "peds": {"ht": "/zh-hant/japan-pediatric-medicines/", "en": "/en/japan-pediatric-medicines/"},
 "specific": {"ht": "/zh-hant/japan-specific-medicines/", "en": "/en/japan-specific-medicines/"},
}

REGIONS = [
{
 "slug": "north-america",
 "name": {"cn": "北美（美国、加拿大）", "ht": "北美（美國、加拿大）", "en": "North America (US & Canada)"},
 "title": {"cn": "美国、加拿大华人健康导航：乙肝、胃癌、肝癌、糖尿病与日本医疗资源", "ht": "美國、加拿大華人健康導覽：B肝、胃癌、肝癌、糖尿病與日本醫療資源", "en": "Health Guide for Chinese Communities in the US and Canada: Hepatitis B, Stomach and Liver Cancer, Diabetes, and Japanese Care Options"},
 "desc": {"cn": "根据美国CDC、卫生部少数族裔健康办公室和美国糖尿病学会的数据，整理美国、加拿大华人需要特别关注的乙肝、胃癌、肝癌、鼻咽癌和糖尿病问题，对应的日本诊疗与药品知识，以及美加两国个人携带药品的官方规定和日本专家咨询入口。",
          "ht": "依據美國CDC、衛生部少數族裔健康辦公室與美國糖尿病學會的資料，整理美國、加拿大華人需要特別留意的B肝、胃癌、肝癌、鼻咽癌與糖尿病，對應的日本診療與藥品知識，以及美加兩國個人攜帶藥品的官方規定與日本專家諮詢管道。",
          "en": "Using data from the US CDC, the HHS Office of Minority Health and the American Diabetes Association, this guide covers the health risks Chinese and other Asian communities in the US and Canada should know about — hepatitis B, stomach and liver cancer, nasopharyngeal cancer and diabetes — with related Japanese medical information, official rules for bringing medicine into each country, and ways to consult Japanese specialists."},
 "issues": [
  ("hbv", {"cn": "美国CDC指出，亚裔约占美国人口的6%，却占美国乙肝感染者的60%以上；感染乙肝的亚裔美国人中，约三分之二不知道自己已被感染。", "ht": "美國CDC指出，亞裔約占美國人口6%，卻占美國B肝感染者60%以上；感染B肝的亞裔美國人中，約三分之二不知道自己已經感染。", "en": "According to the CDC, Asian Americans make up about 6% of the US population but more than 60% of Americans living with hepatitis B, and 2 in 3 Asian Americans with hepatitis B do not know they are infected."}, ["hbv","liver"], 0),
  ("gastric", {"cn": "美国卫生部少数族裔健康办公室的数据显示，2014—2018年，亚太裔男性患胃癌的可能性比非西班牙裔白人男性高70%，亚太裔女性约为两倍；肝癌发病率也接近白人的两倍。", "ht": "美國衛生部少數族裔健康辦公室資料顯示，2014—2018年，亞太裔男性罹患胃癌的機率比非西班牙裔白人男性高70%，亞太裔女性約為兩倍；肝癌發生率也接近白人的兩倍。", "en": "HHS Office of Minority Health data show that in 2014–2018, Asian/Pacific Islander men were 70% more likely than non-Hispanic white men to have stomach cancer, women were twice as likely, and both had almost twice the incidence of liver cancer."}, ["gastric","checkup"], 1),
  ("npc", {"cn": "美国癌症协会的报告指出，亚裔、夏威夷原住民和太平洋岛民总体癌症发病率低于白人，但胃癌、肝癌和鼻咽癌等与感染相关的癌症发病率更高。", "ht": "美國癌症協會的報告指出，亞裔、夏威夷原住民與太平洋島民整體癌症發生率低於白人，但胃癌、肝癌與鼻咽癌等與感染相關的癌症發生率較高。", "en": "An American Cancer Society report notes that while Asian Americans, Native Hawaiians and Pacific Islanders have lower overall cancer rates than non-Hispanic whites, they have higher rates of some infection-related cancers, including stomach, liver and nasopharyngeal cancer."}, ["npc","hn"], 2),
  ("dm", {"cn": "美国糖尿病学会建议，亚裔美国人在BMI达到23（一般人群为25）时就应考虑做糖尿病筛查，因为亚裔往往在体重较轻时就发生2型糖尿病。", "ht": "美國糖尿病學會建議，亞裔美國人在BMI達到23（一般族群為25）時就應考慮做糖尿病篩檢，因為亞裔往往在體重較輕時就出現第2型糖尿病。", "en": "The American Diabetes Association recommends diabetes screening for Asian Americans starting at a BMI of 23 (versus 25 for the general population), because many Asian Americans develop type 2 diabetes at lower body weights."}, ["dm","dmn"], 3),
 ],
 "rules": [
  ({"cn": "美国", "ht": "美國", "en": "United States"}, {"cn": "FDA的一般原则是随身携带不超过90天用量；FDA不允许个人进口FDA已批准药品的外国版本。海外居民赴美可携带或寄送90天用量，含管制成分的药品另有规定。", "ht": "FDA的一般原則是隨身攜帶不超過90天用量；FDA不允許個人輸入FDA已核准藥品的外國版本。外國人赴美可攜帶或寄送90天用量，含管制成分的藥品另有規定。", "en": "FDA's rule of thumb is to bring no more than a 90-day supply. FDA does not permit personal importation of unapproved foreign versions of FDA-approved drugs. Foreign nationals may bring or ship a 90-day supply; controlled substances have separate rules."}, 4),
  ({"cn": "加拿大", "ht": "加拿大", "en": "Canada"}, {"cn": "加拿大卫生部GUI-0116指南规定了个人进口健康产品的条件，处方药的个人进口受到限制。含麻醉药品或管制药物的，最多携带一个疗程或30天用量（取较少者），且不能邮寄入境。", "ht": "加拿大衛生部GUI-0116指引規定個人輸入健康產品的條件，處方藥的個人輸入受到限制。含麻醉藥品或管制藥物者，最多攜帶一個療程或30天用量（取較少者），且不能郵寄入境。", "en": "Health Canada's GUI-0116 guidance sets out when health products may be imported for personal use; personal importation of prescription drugs is restricted. For narcotics or controlled drugs you may bring the lesser of a single course of treatment or a 30-day supply, and they cannot be mailed into Canada."}, 5),
 ],
 "faqs": [
  ({"cn": "在美国体检发现乙肝表面抗原阳性，可以听日本医生的意见吗？", "ht": "在美國健檢發現B肝表面抗原陽性，可以聽日本醫師的意見嗎？", "en": "I tested positive for hepatitis B surface antigen in the US. Can I get a Japanese doctor's opinion?"},
   {"cn": "可以。整理好最近的乙肝病毒DNA、肝功能、肝脏超声或影像报告，通过日本专家第二意见服务提交，由日本医生书面说明对病情和治疗选择的看法。最终治疗仍需由当地主治医生决定。", "ht": "可以。整理好最近的B肝病毒DNA、肝功能、肝臟超音波或影像報告，透過日本專家第二意見服務提交，由日本醫師書面說明對病情與治療選擇的看法。最終治療仍須由當地主治醫師決定。", "en": "Yes. Gather your recent HBV DNA, liver function tests and liver ultrasound or imaging reports and submit them through a Japanese specialist second-opinion service. The Japanese doctor gives a written view of your condition and options; treatment decisions remain with your local physician."}),
  ({"cn": "日本批准、美国还没批准的药，可以带回美国用吗？", "ht": "日本核准、美國尚未核准的藥，可以帶回美國使用嗎？", "en": "Can I bring a drug approved in Japan but not in the US back to the US?"},
   {"cn": "FDA的个人进口政策只是有限的执法裁量，不是权利。是否允许取决于具体药品、数量和用途。本站不提供购买或寄送服务，建议先与美国主治医生和FDA核对。", "ht": "FDA的個人輸入政策只是有限的執法裁量，並非權利。是否允許取決於藥品、數量與用途。本站不提供代購或寄送服務，建議先與美國主治醫師及FDA確認。", "en": "FDA's personal importation policy is limited enforcement discretion, not a right. Whether it applies depends on the drug, quantity and purpose. We do not sell or ship medicine; check with your US physician and FDA first."}),
  ({"cn": "BMI不到25，还需要查糖尿病吗？", "ht": "BMI不到25，還需要檢查糖尿病嗎？", "en": "My BMI is under 25. Do I still need diabetes screening?"},
   {"cn": "美国糖尿病学会建议亚裔从BMI 23开始考虑筛查。是否需要检查，可以和家庭医生讨论。", "ht": "美國糖尿病學會建議亞裔從BMI 23開始考慮篩檢。是否需要檢查，可以和家庭醫師討論。", "en": "The ADA recommends considering screening for Asian Americans from a BMI of 23. Talk with your primary care doctor."}),
 ],
 "sources": [
  ("CDC: Know Hepatitis B", "https://www.cdc.gov/knowhepatitisb/"),
  ("HHS Office of Minority Health: Cancer and Asian Americans", "https://minorityhealth.hhs.gov/index.php/cancer-and-asian-americans"),
  ("American Cancer Society: Cancer statistics for AANHPI (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5325676"),
  ("American Diabetes Association: BMI screening cut point for Asian Americans", "https://www.eurekalert.org/news-releases/627275"),
  ("US FDA: Personal Importation", "https://www.fda.gov/industry/import-basics/personal-importation"),
  ("Health Canada: Bringing health products into Canada for personal use (GUI-0116)", "https://www.canada.ca/en/health-canada/services/drugs-health-products/compliance-enforcement/importation-exportation/personal-use-health-products-guidance/document.html"),
  ("Health Canada: Travelling with medications containing controlled substances", "https://www.canada.ca/en/health-canada/services/health-concerns/controlled-substances-precursor-chemicals/controlled-substances/compliance-monitoring/travelling-into-and-out-of-canada-with-prescription-medication-containing-controlled-substances.html"),
  ("US FDA: Travelling with medications (90-day rule of thumb)", "https://www.fda.gov/ForConsumers/ConsumerUpdates/ucm484154.htm"),
 ],
 "rule_src_extra": {5: [6], 4: [7]},
},
{
 "slug": "southeast-asia",
 "name": {"cn": "东南亚（新加坡、马来西亚、泰国）", "ht": "東南亞（新加坡、馬來西亞、泰國）", "en": "Southeast Asia (Singapore, Malaysia, Thailand)"},
 "title": {"cn": "新加坡、马来西亚、泰国华人健康导航：鼻咽癌、乙肝与肝癌、儿童近视、糖尿病与日本医疗资源", "ht": "新加坡、馬來西亞、泰國華人健康導覽：鼻咽癌、B肝與肝癌、兒童近視、糖尿病與日本醫療資源", "en": "Health Guide for Chinese Communities in Singapore, Malaysia and Thailand: Nasopharyngeal Cancer, Hepatitis B, Childhood Myopia, Diabetes and Japanese Care Options"},
 "desc": {"cn": "根据WHO、新加坡卫生部和东南亚鼻咽癌研究的数据，整理新加坡、马来西亚、泰国华人需要特别关注的鼻咽癌、乙肝与肝癌、儿童近视和糖尿病问题，对应的日本诊疗与药品知识，以及三国个人携带药品的官方规定和日本专家咨询入口。",
          "ht": "依據WHO、新加坡衛生部與東南亞鼻咽癌研究資料，整理新加坡、馬來西亞、泰國華人需要特別留意的鼻咽癌、B肝與肝癌、兒童近視與糖尿病，對應的日本診療與藥品知識，以及三國個人攜帶藥品的官方規定與日本專家諮詢管道。",
          "en": "Using data from WHO, Singapore's Ministry of Health and Southeast Asian research on nasopharyngeal cancer, this guide covers key health risks for Chinese communities in Singapore, Malaysia and Thailand — nasopharyngeal cancer, hepatitis B and liver cancer, childhood myopia and diabetes — with related Japanese medical information, each country's official rules for bringing medicine, and ways to consult Japanese specialists."},
 "issues": [
  ("npc", {"cn": "东南亚鼻咽癌综述指出，鼻咽癌在东亚（尤其中国）、东南亚流行，印尼、马来西亚、新加坡、越南、菲律宾和泰国都是高发地区，中国南方部分地区和东马来西亚的年龄标化发病率可达每10万人20例；鼻咽癌是马来西亚第五常见的癌症。", "ht": "東南亞鼻咽癌綜述指出，鼻咽癌在東亞（尤其中國）與東南亞流行，印尼、馬來西亞、新加坡、越南、菲律賓與泰國都是好發地區，中國南方部分地區與東馬來西亞的年齡標準化發生率可達每10萬人20例；鼻咽癌是馬來西亞第五常見的癌症。", "en": "A review of nasopharyngeal carcinoma (NPC) in Southeast Asia describes it as endemic in East Asia (particularly China) and Southeast Asia, with hotspots in Indonesia, Malaysia, Singapore, Vietnam, the Philippines and Thailand, and age-standardized rates reaching 20 per 100,000 in parts of southern China and East Malaysia. NPC is the fifth most common cancer among Malaysians."}, ["npc","hn"], 0),
  ("hbv", {"cn": "WHO数据显示，慢性乙肝负担最重的是西太平洋区域和非洲区域，西太平洋区域约有1.02亿名慢性感染者。美国癌症协会指出，泰国、越南、中国等多个东亚和东南亚国家的肝癌死亡率居世界前列。", "ht": "WHO資料顯示，慢性B肝負擔最重的是西太平洋區域與非洲區域，西太平洋區域約有1.02億名慢性感染者。美國癌症協會指出，泰國、越南、中國等多個東亞與東南亞國家的肝癌死亡率名列世界前茅。", "en": "WHO reports that the burden of chronic hepatitis B is highest in the Western Pacific and African regions, with about 102 million people chronically infected in the Western Pacific. The American Cancer Society notes that several East and Southeast Asian countries, including Thailand, Vietnam and China, have some of the world's highest liver cancer death rates."}, ["hbv","liver"], 1),
  ("myopia", {"cn": "新加坡卫生部表示，自2001年推行国家近视预防计划以来，小一学生的近视率已下降并稳定在26%（2023年），达到健康促进局30%以下的目标，但近视仍是新加坡重要的公共卫生问题。", "ht": "新加坡衛生部表示，自2001年推動國家近視預防計畫以來，小一學生的近視率已下降並穩定在26%（2023年），達成健康促進局30%以下的目標，但近視仍是新加坡重要的公共衛生問題。", "en": "Singapore's Ministry of Health says myopia prevalence among Primary 1 children has fallen and stabilized at 26% (2023) since the National Myopia Prevention Programme began in 2001, meeting the Health Promotion Board's target of 30% or lower — but myopia remains a major public health issue."}, ["myopia","peds"], 2),
  ("dm", {"cn": "研究显示，亚洲人往往在BMI较低时就发生2型糖尿病，即使体重在“正常”范围，也可能需要筛查。", "ht": "研究顯示，亞洲人往往在BMI較低時就出現第2型糖尿病，即使體重在「正常」範圍，也可能需要篩檢。", "en": "Research shows that Asian adults often develop type 2 diabetes at lower BMI levels, so screening may be needed even at a 'healthy' weight."}, ["dm","dmn"], 3),
 ],
 "rules": [
  ({"cn": "新加坡", "ht": "新加坡", "en": "Singapore"}, {"cn": "新加坡卫生科学局（HSA）规定：药品不属于禁止或需事先批准的成分时，最多可携带3个月用量；部分成分需先申请批准。药品应保留原包装，并有配药药局标注的患者姓名、药名和数量。", "ht": "新加坡衛生科學局（HSA）規定：藥品不屬於禁止或須事先核准的成分時，最多可攜帶3個月用量；部分成分須先申請核准。藥品應保留原包裝，並有配藥藥局標示的患者姓名、藥名與數量。", "en": "Singapore's Health Sciences Authority allows up to 3 months' supply if the medication is not prohibited and needs no approval; some ingredients require prior approval. Medicines should be in original packaging labelled with the patient's name, medicine name and quantity by the dispensing pharmacy."}, 4),
  ({"cn": "马来西亚", "ht": "馬來西亞", "en": "Malaysia"}, {"cn": "马来西亚国家药品管制局（NPRA）规定：入境时作为个人行李携带、供本人或家人使用的药品，数量不超过一人一个月用量时可免于注册要求；通过邮寄进口需要药政执法部门的进口豁免。", "ht": "馬來西亞國家藥品管制局（NPRA）規定：入境時以個人行李攜帶、供本人或家人使用的藥品，數量不超過一人一個月用量時可免於註冊要求；以郵寄輸入須取得藥政執法部門的輸入豁免。", "en": "Malaysia's NPRA exempts medicines carried in personal luggage for your own or your family's use from registration requirements, up to one month's use by one person; importing by post requires an import exemption from the Pharmacy Enforcement Division."}, 5),
  ({"cn": "泰国", "ht": "泰國", "en": "Thailand"}, {"cn": "泰国FDA规定：旅客可携带最多30天个人用量的药品；含第2至4类精神药物的药品，30天以内需附医生证明，31至90天需事先申请许可；含第2类麻醉药品的需事先取得许可。不允许通过邮寄把药品寄入泰国。", "ht": "泰國FDA規定：旅客可攜帶最多30天個人用量的藥品；含第2至4類精神藥物的藥品，30天以內須附醫師證明，31至90天須事先申請許可；含第2類麻醉藥品者須事先取得許可。不允許以郵寄方式將藥品寄入泰國。", "en": "Thailand's FDA allows travellers to carry up to 30 days' supply for personal use. Medicines containing Schedule II–IV psychotropics need a doctor's certificate for up to 30 days and a permit for 31–90 days; Category 2 narcotics need a permit in advance. Bringing in drugs by post is not allowed."}, 6),
 ],
 "faqs": [
  ({"cn": "鼻咽癌放疗后复发，可以了解日本的BNCT吗？", "ht": "鼻咽癌放療後復發，可以了解日本的BNCT嗎？", "en": "My nasopharyngeal cancer recurred after radiotherapy. Can I learn about BNCT in Japan?"},
   {"cn": "可以先了解。日本BNCT的保险适应症包括无法切除的局部晚期或局部复发的头颈癌，但是否适合需要日本医院根据既往放疗计划、MRI等资料评估。一般要先通过第二意见完成资料预审。", "ht": "可以先了解。日本BNCT的健保適應症包括無法切除的局部晚期或局部復發頭頸癌，但是否適合須由日本醫院依過去放療計畫、MRI等資料評估。一般要先透過第二意見完成資料預審。", "en": "Yes. In Japan, BNCT is covered for unresectable locally advanced or locally recurrent head and neck cancer, but suitability depends on the hospital's review of your prior radiotherapy plan, MRI and other records. A second-opinion pre-review usually comes first."}),
  ({"cn": "日本的低浓度阿托品眼药水，新加坡也有吗？", "ht": "日本的低濃度阿托平眼藥水，新加坡也有嗎？", "en": "Is Japan's low-dose atropine eye drop available in Singapore?"},
   {"cn": "新加坡眼科也有低浓度阿托品等近视控制方法，但产品和浓度可能不同。日本的リジュセアミニ点眼液的情况可以参考本站的详细说明，具体用药请咨询当地眼科医生。", "ht": "新加坡眼科也有低濃度阿托平等近視控制方法，但產品與濃度可能不同。日本リジュセアミニ點眼液的資訊可參考本站詳細說明，實際用藥請諮詢當地眼科醫師。", "en": "Singapore eye clinics also offer myopia control including low-dose atropine, but products and strengths may differ. See our page on Japan's Ryjusea Mini for background, and ask your local ophthalmologist about treatment."}),
  ({"cn": "从日本带药回泰国要注意什么？", "ht": "從日本帶藥回泰國要注意什麼？", "en": "What should I know about bringing medicine from Japan to Thailand?"},
   {"cn": "一般药品最多30天用量，精神药物和麻醉药品另有许可要求，而且不能邮寄。日本部分感冒药、止痛药含有在其他国家受管制的成分，出发前应先核对成分。", "ht": "一般藥品最多30天用量，精神藥物與麻醉藥品另有許可要求，而且不能郵寄。日本部分感冒藥、止痛藥含有在其他國家受管制的成分，出發前應先核對成分。", "en": "Ordinary medicines are limited to 30 days' supply, psychotropics and narcotics need extra permits, and mailing is not allowed. Some Japanese cold and pain remedies contain ingredients controlled elsewhere, so check ingredients before you travel."}),
 ],
 "sources": [
  ("Nasopharyngeal Carcinoma in Southeast Asia: Current Landscape and Future Priorities (PMC)", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12742401/"),
  ("WHO: Hepatitis B fact sheet", "https://www.who.int/news-room/fact-sheets/detail/hepatitis-b"),
  ("Singapore MOH: Effectiveness of National Myopia Prevention Programme", "https://www.moh.gov.sg/news-highlights/details/effectiveness-of-national-myopia-prevention-programme-s-strategies-for-primary-school-students"),
  ("Prevalence of diabetes by weight strata among Asian adults (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9587616/"),
  ("Singapore HSA: Travelling with medications to Singapore", "https://www.hsa.gov.sg/travelling-with-medication-and-medical-devices/personal-medications/"),
  ("Malaysia NPRA: FAQ on bringing medicines for personal use", "https://www.npra.gov.my/index.php/en/component/sppagebuilder/988-faq-main-thms-and-natural-product.html"),
  ("Thai FDA: Passenger belongings related to health products", "https://en.fda.moph.go.th/import-inspection-service/bringing-of-health-products-02"),
  ("Incidence of NPC in Pahang, Malaysia (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7909345"),
  ("American Cancer Society: What AANHPI people should know about cancer risk", "https://www.cancer.org/cancer/latest-news/what-asian-american-native-hawaiian-and-pacific-islander-people-should-know-about-cancer-risk-an-experts-view.html"),
  ("Thai FDA: FAQ on drug importation for personal use", "https://en.fda.moph.go.th/entrepreneurs-medicines/category/faqs-medicines"),
 ],
 "issue_src_extra": {0: [7], 1: [8]},
 "rule_src_extra": {6: [9]},
},
{
 "slug": "oceania-europe",
 "name": {"cn": "澳新与欧洲（澳大利亚、新西兰、英国、欧盟）", "ht": "澳紐與歐洲（澳洲、紐西蘭、英國、歐盟）", "en": "Oceania & Europe (Australia, NZ, UK, EU)"},
 "title": {"cn": "澳大利亚、新西兰、英国、欧洲华人健康导航：乙肝、糖尿病、癌症第二意见与日本医疗资源", "ht": "澳洲、紐西蘭、英國、歐洲華人健康導覽：B肝、糖尿病、癌症第二意見與日本醫療資源", "en": "Health Guide for Chinese Communities in Australia, New Zealand, the UK and Europe: Hepatitis B, Diabetes, Cancer Second Opinions and Japanese Care Options"},
 "desc": {"cn": "根据WHO、澳大利亚乙肝监测研究等数据，整理澳大利亚、新西兰、英国和欧洲华人需要特别关注的乙肝、糖尿病以及胃癌、肝癌、鼻咽癌等问题，对应的日本诊疗与药品知识，以及各国个人携带药品的官方规定和日本专家咨询入口。",
          "ht": "依據WHO、澳洲B肝監測研究等資料，整理澳洲、紐西蘭、英國與歐洲華人需要特別留意的B肝、糖尿病以及胃癌、肝癌、鼻咽癌等問題，對應的日本診療與藥品知識，以及各國個人攜帶藥品的官方規定與日本專家諮詢管道。",
          "en": "Using data from WHO and Australian hepatitis B surveillance, this guide covers health risks for Chinese communities in Australia, New Zealand, the UK and Europe — hepatitis B, diabetes, and stomach, liver and nasopharyngeal cancer — with related Japanese medical information, each country's official rules for bringing medicine, and ways to consult Japanese specialists."},
 "issues": [
  ("hbv", {"cn": "澳大利亚的研究显示，在澳大利亚的慢性乙肝感染者中，出生地最常见的国家是中国；南澳州2024年的数据中，感染者最常见的出生地是中国、越南、菲律宾等，最常用的语言包括普通话和粤语。", "ht": "澳洲研究顯示，在澳洲慢性B肝感染者中，出生地最常見的國家是中國；南澳州2024年資料中，感染者最常見的出生地為中國、越南、菲律賓等，最常用的語言包括普通話與粵語。", "en": "Australian research shows that China is the most common country of birth among Australians living with chronic hepatitis B. In South Australia's 2024 data, the most common countries of birth among those affected were China, Vietnam and the Philippines, and the most common languages included Mandarin and Cantonese."}, ["hbv","liver"], 0),
  ("hbvw", {"cn": "WHO估计，2024年全球有2.4亿人感染慢性乙肝，其中接受治疗的不到5%。本页未找到英国和欧盟按华人单独统计的官方乙肝数据，因此引用WHO的全球数据。", "ht": "WHO估計，2024年全球有2.4億人感染慢性B肝，其中接受治療的不到5%。本頁未找到英國與歐盟依華人單獨統計的官方B肝資料，因此引用WHO全球資料。", "en": "WHO estimates that 240 million people were living with chronic hepatitis B in 2024, and fewer than 5% were receiving treatment. We could not find official UK or EU hepatitis B data broken down for Chinese communities, so we cite WHO's global figures."}, ["hbv","check"], 1),
  ("dm", {"cn": "研究显示，亚洲人往往在BMI较低时就发生2型糖尿病，即使体重在“正常”范围，也可能需要筛查。", "ht": "研究顯示，亞洲人往往在BMI較低時就出現第2型糖尿病，即使體重在「正常」範圍，也可能需要篩檢。", "en": "Research shows that Asian adults often develop type 2 diabetes at lower BMI levels, so screening may be needed even at a 'healthy' weight."}, ["dm","dmn"], 2),
  ("gastric", {"cn": "美国癌症协会指出，亚裔人群中胃癌、肝癌和鼻咽癌等与感染相关的癌症发病率较高。乙肝、丙肝与肝癌相关，幽门螺杆菌与胃癌相关。这是美国的数据，可作为海外华人的参考。", "ht": "美國癌症協會指出，亞裔族群中胃癌、肝癌與鼻咽癌等與感染相關的癌症發生率較高。B肝、C肝與肝癌相關，幽門螺旋桿菌與胃癌相關。這是美國資料，可作為海外華人的參考。", "en": "The American Cancer Society notes higher rates of infection-related cancers such as stomach, liver and nasopharyngeal cancer among Asian Americans; hepatitis B and C are linked to liver cancer and H. pylori to stomach cancer. These are US data, offered here as a reference."}, ["gastric","npc"], 3),
 ],
 "rules": [
  ({"cn": "澳大利亚", "ht": "澳洲", "en": "Australia"}, {"cn": "澳大利亚TGA的旅客豁免：可携带供本人或同行家人使用的药品，不超过3个月用量，处方药需携带处方或医生信；不得为他人携带。", "ht": "澳洲TGA的旅客豁免：可攜帶供本人或同行家人使用的藥品，不超過3個月用量，處方藥須攜帶處方或醫師信；不得替他人攜帶。", "en": "Australia's TGA traveller's exemption lets you bring medicines for yourself or an immediate family member travelling with you, up to a 3-month supply; carry the prescription or a doctor's letter for prescription medicines. It is illegal to bring medicines in for someone else."}, 4),
  ({"cn": "新西兰", "ht": "紐西蘭", "en": "New Zealand"}, {"cn": "新西兰Medsafe规定：处方药不超过3个月用量（口服避孕药可为6个月）；含管制药物的不超过1个月用量，并须在入境卡上申报。", "ht": "紐西蘭Medsafe規定：處方藥不超過3個月用量（口服避孕藥可為6個月）；含管制藥物者不超過1個月用量，並須在入境卡上申報。", "en": "New Zealand's Medsafe allows up to a 3-month supply of prescription medicines (6 months for oral contraceptives); controlled drugs are limited to one month's supply and must be declared on the arrival card."}, 5),
  ({"cn": "英国", "ht": "英國", "en": "United Kingdom"}, {"cn": "英国政府规定：最多携带3个月用量；含管制药物的必须放在手提行李中，非英国居民需携带医生证明信（含姓名、旅行日期、药名、剂量和数量、处方者签名）；携带超过3个月用量的管制药物需要个人许可证。", "ht": "英國政府規定：最多攜帶3個月用量；含管制藥物者必須放在手提行李，非英國居民須攜帶醫師證明信（含姓名、旅行日期、藥名、劑量與數量、處方者簽名）；攜帶超過3個月用量的管制藥物須申請個人許可證。", "en": "The UK allows up to a 3-month supply. Medicines containing controlled drugs must be carried in hand luggage; non-residents need a letter showing their name, travel dates, medicines, doses and quantities, signed by the prescriber. Carrying more than 3 months of a controlled drug requires a personal licence."}, 6),
  ({"cn": "欧盟（申根区）", "ht": "歐盟（申根區）", "en": "EU (Schengen area)"}, {"cn": "在申根国家之间携带含麻醉药品或精神药物的处方药，需要依据《申根协定实施公约》第75条开具的证明书，最多30天用量。从非申根国家入境时，各国另有规定。", "ht": "在申根國家之間攜帶含麻醉藥品或精神藥物的處方藥，須依《申根協定施行公約》第75條開立證明書，最多30天用量。從非申根國家入境時，各國另有規定。", "en": "Travelling between Schengen countries with prescribed narcotics or psychotropics requires an Article 75 Schengen certificate, valid for up to 30 days' supply. Rules for arrivals from outside Schengen are set by each country."}, 7),
 ],
 "faqs": [
  ({"cn": "在英国或澳洲确诊癌症，可以同时听日本专家的意见吗？", "ht": "在英國或澳洲確診癌症，可以同時聽日本專家的意見嗎？", "en": "I was diagnosed with cancer in the UK or Australia. Can I also get a Japanese specialist's opinion?"},
   {"cn": "可以。日本专家第二意见以病理报告、影像（最好是原始DICOM）和治疗记录为基础，由日本医生书面说明看法。它不替代当地主治医生，而是帮助您和当地医生讨论治疗选择。", "ht": "可以。日本專家第二意見以病理報告、影像（最好是原始DICOM）與治療紀錄為基礎，由日本醫師書面說明看法。它不取代當地主治醫師，而是協助您與當地醫師討論治療選擇。", "en": "Yes. A Japanese second opinion is based on your pathology report, imaging (ideally original DICOM files) and treatment records, and the Japanese doctor gives a written view. It does not replace your local team; it helps you discuss options with them."}),
  ({"cn": "欧洲各国的携带药品规定都一样吗？", "ht": "歐洲各國的攜帶藥品規定都一樣嗎？", "en": "Are medicine rules the same across Europe?"},
   {"cn": "不完全一样。申根区内的管制药物有统一的第75条证明书制度，但一般药品的数量限制和从非申根国家入境的规定，由各国自行决定，出发前应查询目的地国家的官方信息。", "ht": "不完全一樣。申根區內的管制藥物有統一的第75條證明書制度，但一般藥品的數量限制與從非申根國家入境的規定，由各國自行決定，出發前應查詢目的地國家的官方資訊。", "en": "Not entirely. Controlled drugs within Schengen use the common Article 75 certificate, but limits for ordinary medicines and rules for arrivals from outside Schengen are national. Check the destination country's official guidance before travelling."}),
  ({"cn": "澳洲华人乙肝多，日本在乙肝方面有什么值得了解的？", "ht": "澳洲華人B肝多，日本在B肝方面有什麼值得了解的？", "en": "Hepatitis B is common among Chinese Australians. What is worth knowing about Japan?"},
   {"cn": "日本已批准新型乙肝药物Hibsago（bepirovirsen），本站整理了它的适用条件和“HBsAg转阴”的含义。是否适合，需要结合病毒学指标由医生判断。", "ht": "日本已核准新型B肝藥物Hibsago（bepirovirsen），本站整理了適用條件與「HBsAg轉陰」的意義。是否適合，須結合病毒學指標由醫師判斷。", "en": "Japan has approved Hibsago (bepirovirsen). Our page explains who it is for and what 'HBsAg loss' means. Suitability depends on virological results and a doctor's judgement."}),
 ],
 "sources": [
  ("ANZ Journal of Public Health 2018: Chronic hepatitis B in Australia by country of birth", "https://doaj.org/article/3432c47c01c646abae28be167f87f282"),
  ("WHO: Efforts to eliminate hepatitis deliver gains (Global hepatitis report 2026)", "https://www.who.int/news/item/28-04-2026-efforts-to-eliminate-hepatitis-delivers-gains-but-more-action-needed-to-meet-2030-targets"),
  ("Prevalence of diabetes by weight strata among Asian adults (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9587616/"),
  ("American Cancer Society: What AANHPI people should know about cancer risk", "https://www.cancer.org/cancer/latest-news/what-asian-american-native-hawaiian-and-pacific-islander-people-should-know-about-cancer-risk-an-experts-view.html"),
  ("Australian TGA: Entering Australia with medicines", "https://www.tga.gov.au/products/travelling-medicines-and-medical-devices/entering-australia"),
  ("NZ Medsafe: Personal importation of medicines", "https://www.medsafe.govt.nz/Consumers/Miet/ImportMedicines.asp"),
  ("GOV.UK: Take medicine in or out of the UK", "https://www.gov.uk/take-medicine-in-or-out-uk"),
  ("BfArM: Travelling with narcotic drugs (Schengen Article 75)", "https://bfarm.de/EN/Federal-Opium-Agency/Narcotic-drugs/Travelling-with-narcotic-drugs/_node.html"),
  ("Hepatitis Australia: South Australia hepatitis B data snapshot 2024", "https://assets.nationbuilder.com/hepatitisaustralia/pages/12810/attachments/original/1785124680/WHD_-_Data_Snap_Shots_-_SA.pdf"),
  ("NZ Medsafe: FAQs (controlled drugs one month's supply)", "https://medsafe.govt.nz/compliance/FAQs.asp"),
  ("GOV.UK: Controlled drugs personal licences", "https://www.gov.uk/guidance/controlled-drugs-personal-licences"),
 ],
 "issue_src_extra": {0: [8]},
 "rule_src_extra": {5: [9], 6: [10]},
},
{
 "slug": "greater-china",
 "name": {"cn": "两岸三地（中国大陆、香港、台湾）", "ht": "兩岸三地（中國大陸、香港、台灣）", "en": "Greater China (Mainland China, Hong Kong, Taiwan)"},
 "title": {"cn": "中国大陆、香港、台湾华人健康导航：乙肝、鼻咽癌、儿童近视、糖尿病与日本医疗资源", "ht": "中國大陸、香港、台灣華人健康導覽：B肝、鼻咽癌、兒童近視、糖尿病與日本醫療資源", "en": "Health Guide for Mainland China, Hong Kong and Taiwan: Hepatitis B, Nasopharyngeal Cancer, Childhood Myopia, Diabetes and Japanese Care Options"},
 "desc": {"cn": "根据WHO西太平洋区域、台湾卫生福利部和鼻咽癌流行病学研究的数据，整理中国大陆、香港、台湾需要特别关注的乙肝、鼻咽癌、儿童近视和糖尿病问题，对应的日本诊疗与药品知识，以及三地携带药品入境的官方规定和日本专家咨询入口。",
          "ht": "依據WHO西太平洋區域、台灣衛生福利部與鼻咽癌流行病學研究資料，整理中國大陸、香港、台灣需要特別留意的B肝、鼻咽癌、兒童近視與糖尿病，對應的日本診療與藥品知識，以及三地攜帶藥品入境的官方規定與日本專家諮詢管道。",
          "en": "Using data from WHO's Western Pacific Region, Taiwan's Ministry of Health and Welfare and NPC epidemiology research, this guide covers key health issues in Mainland China, Hong Kong and Taiwan — hepatitis B, nasopharyngeal cancer, childhood myopia and diabetes — with related Japanese medical information, official rules for bringing medicine into each place, and ways to consult Japanese specialists."},
 "issues": [
  ("hbv", {"cn": "WHO西太平洋区域指出，该区域有超过1亿人感染乙肝或丙肝，约占全球负担的三分之一，中国、菲律宾和越南等人口大国病例数多，该区域的肝炎死亡人数占全球40%以上。", "ht": "WHO西太平洋區域指出，該區域有超過1億人感染B肝或C肝，約占全球負擔的三分之一，中國、菲律賓與越南等人口大國病例數多，該區域的肝炎死亡人數占全球40%以上。", "en": "WHO's Western Pacific office says more than 100 million people in the region live with hepatitis B or C — about one third of the global burden — with large numbers in China, the Philippines and Viet Nam, and the region accounts for more than 40% of global hepatitis deaths."}, ["hbv","liver"], 0),
  ("npc", {"cn": "流行病学研究显示，鼻咽癌高发区集中在中国南方，尤其是广东省，发病率约为每10万人年20至40例；香港和澳门男性的年龄标化发病率分别约为每10万人年14.4和15.7例。", "ht": "流行病學研究顯示，鼻咽癌好發地區集中在中國南方，尤其廣東省，發生率約為每10萬人年20至40例；香港與澳門男性的年齡標準化發生率分別約為每10萬人年14.4與15.7例。", "en": "Epidemiological studies show NPC is concentrated in southern China, particularly Guangdong, at roughly 20–40 cases per 100,000 person-years; age-standardized rates among men in Hong Kong and Macao are about 14.4 and 15.7 per 100,000."}, ["npc","hn"], 1),
  ("myopia", {"cn": "台湾卫生福利部国民健康署的数据显示，幼儿园大班近视率约9%，小学一年级升至19.8%，到小学六年级已达70.6%。", "ht": "台灣衛福部國民健康署資料顯示，幼兒園大班近視盛行率約9%，國小一年級增加至19.8%，到國小六年級已上升至70.6%。", "en": "Taiwan's Health Promotion Administration reports myopia prevalence of about 9% in the final year of kindergarten, rising to 19.8% in first grade and 70.6% by sixth grade."}, ["myopia","peds"], 2),
  ("dm", {"cn": "研究显示，亚洲人往往在BMI较低时就发生2型糖尿病，即使体重在“正常”范围，也可能需要筛查。", "ht": "研究顯示，亞洲人往往在BMI較低時就出現第2型糖尿病，即使體重在「正常」範圍，也可能需要篩檢。", "en": "Research shows that Asian adults often develop type 2 diabetes at lower BMI levels, so screening may be needed even at a 'healthy' weight."}, ["dm","dmn"], 3),
 ],
 "rules": [
  ({"cn": "中国大陆", "ht": "中國大陸", "en": "Mainland China"}, {"cn": "海关总署《进出境行李物品监管办法》规定：进出境行李物品应当符合合理自用的要求，超过合理自用数量的按货物办理手续；携带国家限制性管理的物品，应符合限额、限量要求并提交许可证件。精神药品、麻醉药品受严格管理，例如纳呋拉啡自2024年7月1日起按第二类精神药品管理。", "ht": "海關總署《進出境行李物品監管辦法》規定：進出境行李物品應符合合理自用要求，超過合理自用數量者按貨物辦理手續；攜帶國家限制性管理物品者，應符合限額、限量要求並提交許可證件。精神藥品、麻醉藥品受嚴格管理，例如納呋拉啡自2024年7月1日起列為第二類精神藥品管理。", "en": "China Customs rules require that baggage be for reasonable personal use; amounts beyond that are handled as goods, and restricted items must meet quantity limits and be accompanied by permits. Psychotropic and narcotic medicines are strictly controlled — for example, nalfurafine has been regulated as a Class II psychotropic since July 1, 2024."}, 4),
  ({"cn": "香港", "ht": "香港", "en": "Hong Kong"}, {"cn": "根据香港法例，携带药剂产品入境原则上需要卫生署签发的进口许可证；随身行李中供个人使用的合理数量可获豁免。含危险药物或受管制成分的药品受《危险药物条例》等规管，未在香港注册的药品不得销售。", "ht": "依香港法例，攜帶藥劑製品入境原則上須有衞生署簽發的進口許可證；隨身行李中供個人使用的合理數量可獲豁免。含危險藥物或受管制成分的藥品受《危險藥物條例》等規管，未在香港註冊的藥品不得售賣。", "en": "Under Hong Kong law, importing pharmaceutical products generally requires a Department of Health import licence, but a reasonable quantity for personal use in personal baggage is exempt. Medicines containing dangerous drugs or controlled ingredients are regulated under the Dangerous Drugs Ordinance and other laws, and unregistered medicines may not be sold."}, 5),
  ({"cn": "台湾", "ht": "台灣", "en": "Taiwan"}, {"cn": "台湾食药署规定：处方药未携带医生处方笺的，以2个月用量为限；携带处方笺的，不得超过处方开立的合理用量，且最多6个月用量。管制药品须凭处方笺，最多6个月用量；寄送一般药品回台需向食药署申请核准，管制药品不得邮寄或快递。", "ht": "台灣食藥署規定：處方藥未攜帶醫師處方箋者，以2個月用量為限；攜帶處方箋者，不得超過處方箋開立之合理用量，且至多6個月用量。管制藥品須憑處方箋，至多6個月用量；寄送一般藥品回國須向食藥署申請核准，管制藥品不得郵寄或快遞。", "en": "Taiwan's FDA allows up to 2 months' supply of a prescription medicine without a prescription, or up to the prescribed quantity (maximum 6 months) with one. Controlled drugs require a prescription and are limited to 6 months; mailing ordinary medicines into Taiwan requires TFDA approval, and controlled drugs may not be mailed or couriered."}, 6),
 ],
 "faqs": [
  ({"cn": "在国内做完鼻咽癌放疗后复发，怎样咨询日本医院？", "ht": "鼻咽癌放療後復發，要怎麼諮詢日本醫院？", "en": "My nasopharyngeal cancer recurred after radiotherapy. How do I consult a Japanese hospital?"},
   {"cn": "先整理既往放疗计划、放疗剂量记录、最近的MRI原始影像和病理报告，通过日本专家第二意见完成资料预审。日本医院会根据这些资料判断是否适合进一步评估，例如BNCT或其他治疗。", "ht": "先整理過去的放療計畫、劑量紀錄、最近的MRI原始影像與病理報告，透過日本專家第二意見完成資料預審。日本醫院會依這些資料判斷是否適合進一步評估，例如BNCT或其他治療。", "en": "Gather your prior radiotherapy plan and dose records, recent original MRI images and pathology reports, and start with a Japanese second-opinion pre-review. The Japanese hospital will judge from these whether further assessment — such as BNCT or other treatment — is appropriate."}),
  ({"cn": "从日本买的药带回国，数量有什么限制？", "ht": "從日本買的藥帶回台灣，數量有什麼限制？", "en": "Are there limits on medicine brought back from Japan?"},
   {"cn": "大陆要求合理自用，香港要求个人合理数量，台湾对处方药有2个月、6个月的明确限量。含管制成分的药品无论在哪里都受严格管理，出发前应先核对成分。本站不提供代购或邮寄服务。", "ht": "台灣對處方藥有2個月、6個月的明確限量，香港要求個人合理數量，中國大陸要求合理自用。含管制成分的藥品無論在哪裡都受嚴格管理，出發前應先核對成分。本站不提供代購或寄送服務。", "en": "Taiwan sets explicit 2-month and 6-month limits for prescription medicines, Hong Kong allows a reasonable personal quantity, and mainland China requires reasonable personal use. Controlled ingredients are tightly regulated everywhere, so check ingredients first. We do not sell or ship medicine."}),
  ({"cn": "孩子近视加深很快，日本有什么值得了解的？", "ht": "孩子近視加深很快，日本有什麼值得了解的？", "en": "My child's myopia is worsening fast. What is worth knowing about Japan?"},
   {"cn": "日本在2024年批准了儿童用低浓度阿托品眼药水リジュセアミニ点眼液，本站整理了它与欧美产品的区别。是否适合，应由当地眼科医生检查后决定，同时坚持户外活动。", "ht": "日本在2024年核准兒童用低濃度阿托平眼藥水リジュセアミニ點眼液，本站整理了它與歐美產品的差異。是否適合，應由當地眼科醫師檢查後決定，同時持續戶外活動。", "en": "Japan approved low-dose atropine eye drops for children (Ryjusea Mini) in 2024; our page explains how it differs from products elsewhere. Your local ophthalmologist should decide whether it suits your child, alongside daily outdoor time."}),
 ],
 "sources": [
  ("WHO Western Pacific: Remarks at the UN Group of Friends to Eliminate Hepatitis (2024)", "https://www.who.int/westernpacific/newsroom/speeches/detail/remarks-at-the-third-annual-meeting-of-the-un-group-of-friends-to-eliminate-hepatitis"),
  ("Incidence of NPC in Pahang, Malaysia — review of southern China and Hong Kong rates (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7909345"),
  ("台灣衛生福利部：學齡前兒童視力篩檢試辦計畫（近視盛行率）", "https://www.mohw.gov.tw/cp-2704-83963-1.html"),
  ("Prevalence of diabetes by weight strata among Asian adults (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9587616/"),
  ("中国政府网：海关总署《中华人民共和国海关进出境行李物品监管办法》", "https://www.gov.cn/zhengce/zhengceku/202502/content_7005697.htm"),
  ("HK01：攜帶含受管制成分藥物回港的規定（衞生署進口許可證豁免）", "https://www.hk01.com/社會新聞/60377366/遊日本帶含受管制成分藥物回港會否違法-須符2條件才可獲豁免"),
  ("台灣食藥署：入境攜帶食藥醫粧限自用（2025年6月）", "https://www.fda.gov.tw/TC/newsContent.aspx?cid=4&id=t623657"),
 ],
},
]

# Japan entry rule (for patients coming to Japan)
JP_RULE = {"cn": "来日本就医时携带自己的药：日本海关规定，个人使用的内服药一般以2个月用量为限，外用药每种24件以内；对人体有害的物品无论数量都禁止入境。",
           "ht": "來日本就醫時攜帶自己的藥：日本海關規定，個人使用的內服藥一般以2個月用量為限，外用藥每種24件以內；對人體有害的物品無論數量都禁止入境。",
           "en": "Bringing your own medicine when you come to Japan for care: Japan Customs generally allows up to 2 months' supply of oral medicines for personal use and up to 24 items of each topical medicine; harmful substances are prohibited regardless of quantity."}
JP_SRC = ("Japan Customs: Guide for travellers (Chinese edition)", "https://www.customs.go.jp/zeikan/pamphlet/guide_c.pdf")
