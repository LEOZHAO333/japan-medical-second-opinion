"""Simplified → Traditional Chinese for Taiwan readers, tuned for medical text (Founder 2026-11-30:
繁體版要以台灣人的習慣描述). Used by every Traditional generator (build_pillars.hant).

Step 1: OpenCC s2tw — characters and Taiwan variant forms only.
        Not s2twp: its IT phrase table turns 局部→區域性, 图像→影象, 类型→型別, 项目→專案, 文件→檔案,
        对象→物件, 支持→支援, 窗口→視窗, 远程→遠端, which is wrong in medical text.
Step 2: TW_TERMS below — Taiwan medical and everyday wording, applied in order (longer / more specific first).
        Add a pair here when a Taiwan reader flags an expression; then rebuild the Traditional pages.
"""
import re

TW_TERMS = [
    # --- people and places
    ("慢病導航", "慢性病導航"), ("具體制劑", "具體製劑"), ("家庭醫生", "家庭醫師"), ("醫生", "醫師"), ("護士", "護理師"), ("藥劑師", "藥師"),
    ("藥店", "藥局"), ("藥房", "藥局"), ("醫保", "健保"),
    # --- visits and follow-up
    ("隨訪", "追蹤"), ("複診", "回診"), ("篩查", "篩檢"), ("並發症", "併發症"),
    # --- tests and imaging
    ("超聲波", "超音波"), ("超聲", "超音波"), ("B超", "超音波"), ("核磁共振", "磁振造影"),
    ("內窺鏡", "內視鏡"), ("內鏡", "內視鏡"), ("造影劑", "顯影劑"),
    ("血常規", "血液常規"), ("尿常規", "尿液常規"), ("腫瘤標誌物", "腫瘤標記"), ("標誌物", "標記"),
    ("白細胞", "白血球"), ("紅細胞", "紅血球"), ("轉氨酶", "轉胺酶"), ("肌酐", "肌酸酐"),
    ("幽門螺桿菌", "幽門螺旋桿菌"),
    # --- diseases and organs
    ("胰腺", "胰臟"), ("前列腺", "攝護腺"), ("乳腺癌", "乳癌"), ("結直腸癌", "大腸直腸癌"),
    ("心肌梗死", "心肌梗塞"), ("腦梗死", "腦梗塞"), ("腦卒中", "腦中風"),
    ("阿爾茨海默病", "阿茲海默症"), ("阿爾茨海默", "阿茲海默"), ("帕金森病", "帕金森氏症"),
    ("老年癡呆", "失智症"), ("艾滋病", "愛滋病"),
    # --- treatment and drugs
    ("靶向", "標靶"), ("單克隆抗體", "單株抗體"), ("重離子", "重粒子"), ("硼中子俘獲", "硼中子捕獲"),
    ("甲狀腺激素", "甲狀腺素"), ("糖皮質激素", "類固醇"), ("外用激素", "外用類固醇"), ("鼻用激素", "鼻用類固醇"),
    ("激素副作用", "類固醇副作用"), ("談激素色變", "談類固醇色變"), ("激素替代", "荷爾蒙補充"),
    ("激素水平", "荷爾蒙濃度"), ("孕激素", "黃體素"),
    ("對乙酰氨基酚", "乙醯胺酚"), ("對乙醯氨基酚", "乙醯胺酚"), ("乙酰氨基酚", "乙醯胺酚"), ("酰", "醯"),
    ("說明書", "仿單"), ("維生素", "維他命"), ("輸液", "點滴"),
    # --- quality, channels, everyday words
    ("質量", "品質"), ("渠道", "管道"), ("信息", "資訊"), ("視頻", "影片"), ("鏈接", "連結"),
    ("網絡", "網路"), ("互聯網", "網際網路"), ("默認", "預設"), ("軟件", "軟體"), ("屏幕", "螢幕"),
    ("打印", "列印"), ("複印", "影印"), ("文件夾", "資料夾"), ("郵箱", "信箱"), ("搜索", "搜尋"),
    ("登錄", "登入"), ("二維碼", "QR碼"), ("博客", "部落格"), ("人工智能", "人工智慧"), ("納米", "奈米"),
    ("激光", "雷射"), ("出租車", "計程車"), ("自行車", "腳踏車"), ("酸奶", "優格"), ("土豆", "馬鈴薯"),
    ("西紅柿", "番茄"), ("方便麵", "泡麵"), ("盒飯", "便當"), ("發佈", "發布"),
    # --- round 2 (Founder review of live pages, 2026-11-30)
    ("甲型流感", "A型流感"), ("乙型流感", "B型流感"), ("甲流", "A型流感"), ("乙流", "B型流感"),
    ("人群", "族群"),
    ("“", "「"), ("”", "」"), ("‘", "『"), ("’", "』"),  # Taiwan uses 「」『』 quotation marks
]
# undo 質量→品質 where 質量 means mass (BMI = 身體質量指數 in Taiwan)
POST_FIX = [("體品質指數", "身體質量指數"), ("身身體質量", "身體質量"), ("平臺", "平台"), ("瞭解", "了解")]
# OpenCC s2tw mis-conversions (发红→髮紅, 只是→隻是, 表现→錶現, 和面部→和麵部 ...) and guarded rules.
# 體檢→健檢 must not touch 身體檢查 / 抗體檢測 (round-2 bug found 2026-12-01).
CHAR_FIX = [("錶現", "表現"), ("錶示", "表示"), ("排洩", "排泄"), ("和麵", "和面"), ("頻髮", "頻發"), ("繼髮", "繼發"),
            ("衝淨", "沖淨"), ("衝洗", "沖洗")]
REGEX = [
    (r"(?<![身抗整])體檢(?![測查驗])", "健檢"),
    (r"髮(?=[紅紫炎癢黃白燒情抖熱黑青硬燙作病])", "發"),
    (r"(?<![一兩二三四五六七八九十每幾另哪某這那多單整])隻", "只"),
    (r"(?<!子)宮頸", "子宮頸"),
]
_cc = None


def to_tw(text):
    global _cc
    if _cc is None:
        import opencc
        _cc = opencc.OpenCC("s2tw")
    out = _cc.convert(text)
    for a, b in CHAR_FIX:
        out = out.replace(a, b)
    for a, b in TW_TERMS:
        out = out.replace(a, b)
    for pat, rep in REGEX:
        out = re.sub(pat, rep, out)
    for a, b in POST_FIX:
        out = out.replace(a, b)
    return out
