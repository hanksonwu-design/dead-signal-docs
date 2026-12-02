import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, "wire4.py"), encoding="utf-8").read().replace('print("done")', ""))

GREY = (110, 110, 110); MID = (90, 90, 90); FAINT = (190, 186, 176); YEL = (220, 180, 0)

def sub_row(f, names, active, x=96, y=140, w=170):
    for n in names:
        on = n == active
        f.R(x, y, x + w, y + 44, fill=TABON if on else TABOFF, outline=LINE, width=3 if on else 1)
        f.T(x + w / 2, y + 22, n, 26, "Bold" if on else "Regular", anchor="mm"); x += w + 10
    return x

def board_head(f, title, tag):
    f.T(996, 140, title, 30, "Bold")
    f.R(1664, 136, 1824, 184, fill=TABON, outline=LINE, width=2); f.T(1744, 160, "選題 ▼", 26, anchor="mm")
    f.R(996, 200, 996 + f.tw(tag, 26, "Bold") + 32, 244, fill=TABON, outline=LINE, width=3)
    f.T(1012, 222, tag, 26, "Bold", anchor="lm")

def btn(f, x0, y0, x1, y1, t, sz=26, bold=False, on=True, outline=None, w=2):
    f.R(x0, y0, x1, y1, fill=TABON if on else (228, 224, 214), outline=outline or (LINE if on else FAINT), width=w)
    f.T((x0 + x1) / 2, (y0 + y1) / 2, t, sz, "Bold" if bold else "Regular", fill=INK if on else (160, 156, 146), anchor="mm")

def wave(f, x, y, open_=True):
    pts = [(x + k * 3, y + 8 * math.sin(k * 0.9)) for k in range(10)]
    f.L(pts, fill=INK, width=2)

REC = ["已完成推理", "未解疑點", "訊息紀錄"]

# ===== 07 紀錄：已完成推理（加子頁） =====
f = new1920("07　紀錄／已完成推理（唯讀回看）", [
    "「5 紀錄」分三個子頁：已完成推理／未解疑點／訊息紀錄；C／View 切子頁。取代原本調查板的「已鎖定」頁籤。",
    "左頁列已完成的題目（依幕次），右頁重現當時的排法、選定的說法與人物板改寫前後。唯讀；「閱讀原文」照樣以覆層打開。"])
tabs5(f, "紀錄", dots=())
x = sub_row(f, REC, "已完成推理"); keycap(f, x, 162, "C／View")
f.R(760, 144, 924, 184, fill=TABON, outline=LINE, width=2); f.T(842, 164, "第一幕 ▼", 24, anchor="mm")
for i in range(8):
    y = 204 + i * 94
    if i == 1: f.R(88, y - 6, 932, y + 92, outline=FOCUS, width=5)
    f.R(96, y, 924, y + 86, fill=CARD, outline=LINE, width=2)
    f.T(120, y + 10, f"題目標題 {i + 1}", 28, "Bold"); f.T(120, y + 50, "○○室・" + ("時序軌" if i % 3 else "人物板"), 24, fill=MID)
    f.P([(884, y), (924, y), (924, y + 40)], fill=MID, outline=LINE)
pager(f, 96, 924, "第 1 頁／2")
f.T(996, 140, "題目標題 2", 34, "Bold"); f.T(1824, 160, "第一幕・○○室", 24, fill=GREY, anchor="rm")
slots(f, y=236, h=200, filled={0: 1, 1: 2, 2: 3})
f.T(996, 466, "選定的說法", 24, "Bold", fill=MID)
f.R(996, 500, 1824, 560, fill=CARD, outline=LINE, width=2); f.T(1016, 530, "說法二：一句完整的推論", 28, anchor="lm")
f.T(996, 600, "人物板改寫（本題相關）", 24, "Bold", fill=MID)
for i, n in enumerate(["改寫前", "改寫後"]):
    xx = 996 + i * 420
    f.R(xx, 636, xx + 408, 900, fill=CARD, outline=LINE, width=2); f.T(xx + 16, 648, n, 26, "Bold")
    if i == 0:
        t = "主角原本的敘述"; f.T(xx + 16, 700, t, 28, fill=(120, 120, 120)); f.L([(xx + 12, 720), (xx + 20 + f.tw(t, 28), 718)], fill=(130, 130, 130), width=3)
    else: f.T(xx + 16, 700, "被證據改寫後的內容", 28, "Bold")
    bars(f, xx + 16, 760, [360, 300], gap=34)
hint(f, "方向鍵 移動　R 原文　C 子頁　Esc 返回")
f.vdim(204, 290, 940, "86", BLUE)
f.rulers([0, 96, 924, 996, 1404, 1824, 1920], [0, 140, 204, 236, 436, 500, 560, 636, 900, 1016, 1080])
f.save("07_record.png")

# ===== 12 路線 =====
nodes = {
    1: (0, 250, "梯間", "exp"), 2: (0, 560, "？？？", "adj"), 3: (2, 250, "排程室", "exp"),
    4: (2, 560, "走廊 A", "cur"), 5: (2, 810, "儲物間", "exp"), 6: (4, 560, "機房", "lock"),
    7: (5, 250, "宿舍", "exp"), 8: (6, 810, "貨梯廳", "exp"), 9: (8, 250, "梯間", "exp"), 10: (8, 560, "外段", "oneway")}
relay = {5, 7}; unsolved = {3, 5}; newv = {5}
edges = [(1, 3), (1, 2), (3, 4), (4, 5), (4, 6), (3, 7), (7, 9), (9, 10)]
def npos(k): fl, x, _, _ = nodes[k]; return x, 249 + fl * 70

def draw_route(f, focus=5):
    f.T(96, 140, "路線", 36, "Bold")
    btn(f, 214, 144, 414, 184, "樓段 21F–30F ▼", 24)
    for i in range(10):
        y = 214 + i * 70
        f.L([(150, y + 70), (924, y + 70)], fill=(214, 208, 194), width=1)
        f.T(104, y + 35, f"{30 - i}F", 22, fill=GREY, anchor="lm")
    for a, b in edges:
        (x0, y0), (x1, y1) = npos(a), npos(b)
        if (a, b) == (9, 10):
            f.L([(x0, y0), (x1, y1)], fill=INK, width=3)
            f.P([(x1 - 75, y1), (x1 - 95, y1 - 12), (x1 - 95, y1 + 12)], fill=INK)
        else: f.L([(x0, y0), (x1, y1)], fill=INK, width=3)
    (x0, y0), (x1, y1) = npos(5), npos(8)
    n = 12
    for k in range(n):
        f.L([(x0, y0 + 24 + (y1 - y0 - 48) * k / n), (x1, y0 + 24 + (y1 - y0 - 48) * (k + 1) / n)], fill=YEL if k % 2 == 0 else INK, width=6)
    f.T(x0 + 18, (y0 + y1) / 2, "結構中斷", 22, "Bold", fill=MID, anchor="lm")
    for k, (fl, x, name, st) in nodes.items():
        cx, cy = npos(k)
        x0, y0, x1, y1 = cx - 75, cy - 24, cx + 75, cy + 24
        if k == focus: f.R(x0 - 8, y0 - 8, x1 + 8, y1 + 8, outline=FOCUS, width=6)
        if st == "cur": f.R(x0, y0, x1, y1, fill=INK); f.T(cx, cy, name, 24, "Bold", fill=(255, 255, 255), anchor="mm")
        elif st == "adj":
            f.R(x0, y0, x1, y1, fill=PAPER); dash(f, x0, y0, x1, y1, step=14); f.T(cx, cy, name, 24, fill=GREY, anchor="mm")
        else:
            f.R(x0, y0, x1, y1, fill=CARD, outline=LINE, width=2); f.T(cx, cy, name, 24, anchor="mm")
        if st == "lock":
            f.E(x1 - 30, y0 + 8, x1 - 14, y0 + 24, outline=INK, width=2); f.R(x1 - 26, y0 + 20, x1 - 18, y0 + 34, fill=INK)
        if st == "oneway": f.T(cx, y1 + 18, "← 不可回訪", 20, fill=MID, anchor="mm")
        if k in relay: f.R(x0 + 4, y1 - 10, x0 + 52, y1 + 12, fill=(255, 255, 255), outline=LINE); f.T(x0 + 28, y1 + 1, "中繼", 16, "Bold", anchor="mm")
        if k in unsolved: wave(f, x1 + 8, cy - 8)
        if k in newv: f.P([(x1 + 36, cy - 22), (x1 + 48, cy - 22), (x1 + 48, cy - 10)], fill=MID)
    f.R(96, 960, 300, 1016, outline=LINE, fill=TABON); f.T(198, 988, "［  上一樓段", 26, anchor="mm")
    f.T(510, 988, "21F–30F", 26, "Bold", anchor="mm")
    f.R(720, 960, 924, 1016, outline=LINE, fill=TABON); f.T(822, 988, "下一樓段  ］", 26, anchor="mm")

def route_detail(f, relay_ok=True):
    f.T(996, 140, "儲物間", 34, "Bold"); f.T(1824, 160, "28F・已探索・安全中繼", 24, fill=GREY, anchor="rm")
    photo(f, 996, 204, 1404, 444, "最後看到的房間樣子", 22)
    f.T(1428, 204, "這裡還有", 24, "Bold", fill=MID)
    f.T(1428, 244, "～ 有未解訊號", 26); f.T(1428, 284, "◤ 有新殘留訊號", 26)
    f.T(1428, 330, "（不說是哪件證據）", 22, fill=GREY)
    f.T(996, 474, "已知出口", 24, "Bold", fill=MID)
    for i, (a, b) in enumerate([("西側門 → 走廊 A", "連通"), ("貨梯 → 貨梯廳", "結構中斷"), ("北窗", "未查看")]):
        y = 512 + i * 56
        f.R(996, y, 1824, y + 48, fill=CARD, outline=LINE); f.T(1016, y + 24, a, 26, anchor="lm"); f.T(1804, y + 24, b, 24, fill=MID, anchor="rm")
    btn(f, 996, 700, 1316, 756, "快速返回到這裡", 26, True, relay_ok)
    f.T(1336, 728, "不耗體力・需沿途已走通", 22, fill=GREY, anchor="lm")
    f.T(996, 790, "圖例", 24, "Bold", fill=MID)
    leg = [("■ 目前位置", "□ 已探索"), ("┅ 相鄰未探索", "～ 有未解訊號"), ("◤ 新增回訪內容", "黃黑線 結構中斷"), ("鎖 集團封鎖", "← 不可回訪")]
    for i, (a, b) in enumerate(leg):
        f.T(996, 826 + i * 36, a, 22); f.T(1400, 826 + i * 36, b, 22)

f = new1920("12　路線：疊樓節點圖（M 直達）", [
    "左頁＝目前樓段的節點圖，［ ］換樓段（每段 10 層）；方向鍵沿通路移動焦點，走出本段邊緣就自動換段；按 M 打開時焦點停在「目前位置」。",
    "只顯示房間與路線，不顯示距離、比例或怨靈位置；未知房間不提前揭露。體力歸零時照樣可看。潛行中整頁不能開。",
    "右頁＝焦點節點的詳情：最後看到的樣子、未解訊號（不說內容）、已知出口；安全中繼才出現「快速返回」。"])
tabs5(f, "路線", dots=()); draw_route(f); route_detail(f)
hint(f, "方向鍵 沿通路移動　E 快速返回　［ ］ 換樓段　Esc 返回")
f.vdim(214, 284, 940, "70", BLUE); f.hdim(735, 885, 196, "150", BLUE)
f.rulers([0, 96, 924, 996, 1404, 1824, 1920], [0, 140, 214, 914, 1016, 1080])
f.save("12_route.png")

# ===== 13 快速返回確認 =====
f = new1920("13　路線：快速返回確認", [
    "出發前逐段重驗：沿途實際走通、門禁與機關仍開。可以就按 E 出發（1.2 秒路線淡化）；條件改變就停在最後有效的安全點。",
    "不能快速返回時按鈕變灰並寫出原因，例如：沿途有待觸發的事件、要跨單向門／幕界、目的地是威脅房。不代收線索、不重發物品。"])
tabs5(f, "路線", dots=()); draw_route(f); route_detail(f)
from PIL import Image, ImageDraw
ov = Image.new("RGBA", f.im.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
od.rectangle([f.OX + 40, f.OY + 128, f.OX + 1880, f.OY + 1040], fill=(30, 26, 20, 120))
f.im = Image.alpha_composite(f.im.convert("RGBA"), ov).convert("RGB"); f.d = ImageDraw.Draw(f.im)
f.R(1096, 280, 1724, 780, fill=CARD, outline=LINE, width=3)
f.T(1124, 300, "快速返回：走廊 A → 儲物間", 30, "Bold")
for i, t in enumerate(["✓ 走廊 A → 儲物間：已實際走通", "✓ 西側門：仍開著", "✓ 沿途沒有待觸發的事件", "✓ 目的地不是威脅房"]):
    f.T(1124, 370 + i * 50, t, 26)
f.T(1124, 590, "不耗體力。抵達後照常看到房間的變化。", 24, fill=GREY)
btn(f, 1124, 660, 1404, 720, "出發", 28, True, outline=FOCUS, w=5)
btn(f, 1424, 660, 1696, 720, "取消", 28)
f.R(1096, 820, 1824, 940, fill=CARD, outline=LINE, width=2)
f.T(1116, 834, "另一例：前往宿舍", 24, "Bold", fill=MID)
btn(f, 1116, 878, 1376, 926, "快速返回到這裡", 22, False, False)
f.T(1392, 902, "沿途有待觸發的事件，請正常通行。", 22, fill=MID, anchor="lm")
hint(f, "←→ 選擇　E 確認　Esc 取消")
f.rulers([0, 996, 1096, 1724, 1824, 1920], [0, 280, 780, 820, 940, 1080])
f.save("13_route_fast_return.png")

# ===== 14 未解疑點 =====
f = new1920("14　紀錄／未解疑點（支線）", [
    "只列已發現的支線，不列未發現的、不顯示總數或收集率。每條支線：已取得的來源、比對欄、自動寫入的比對摘要、「主動歸檔」；玩家不必打字。",
    "支線頁不遠端開門；巡檢捷徑線只在現場操作完成後才出現在路線頁。R30 不可逆前提示可回 R29 補查，只給「返回／繼續」。"])
tabs5(f, "紀錄", dots=())
x = sub_row(f, REC, "未解疑點"); keycap(f, x, 162, "C／View")
for i, (t, s) in enumerate([("疑點標題 1", "進行中"), ("疑點標題 2", "進行中"), ("疑點標題 3", "已歸檔")]):
    y = 204 + i * 94
    if i == 0: f.R(88, y - 6, 932, y + 92, outline=FOCUS, width=5)
    f.R(96, y, 924, y + 86, fill=CARD, outline=LINE, width=2)
    f.T(120, y + 10, t, 28, "Bold"); f.T(120, y + 50, "最近更新：○○室", 24, fill=MID)
    btn(f, 760, y + 21, 912, y + 65, s, 24)
f.T(510, 520, "（只顯示已發現的支線）", 24, fill=GREY, anchor="mm")
f.T(996, 140, "疑點標題 1", 34, "Bold"); f.T(1824, 160, "第二幕起・進行中", 24, fill=GREY, anchor="rm")
f.T(996, 204, "已取得的來源", 24, "Bold", fill=MID)
for i in range(3):
    xx = 996 + i * 284
    if i == 1: f.R(xx - 8, 236, xx + 268, 412, outline=FOCUS, width=5)
    card2(f, xx, 244, 260, 160, f"來源 {i + 1}", s=0.62)
f.T(996, 440, "比對", 24, "Bold", fill=MID)
for i, n in enumerate(["來源 1 寫的", "來源 2 寫的"]):
    xx = 996 + i * 420
    f.R(xx, 476, xx + 408, 700, fill=CARD, outline=LINE, width=2); f.T(xx + 16, 488, n, 26, "Bold"); bars(f, xx + 16, 540, [360, 320, 220], gap=40)
f.T(996, 730, "比對摘要（比對完成後自動寫入）", 24, "Bold", fill=MID); f.R(996, 766, 1824, 836, fill=CARD, outline=LINE); f.T(1016, 801, "一行摘要：兩份來源在哪一點對上、哪一點對不上", 26, anchor="lm")
btn(f, 1564, 860, 1824, 916, "主動歸檔", 26, True)
f.T(996, 888, "歸檔後移到清單下方，仍可回看", 22, fill=GREY, anchor="lm")
hint(f, "方向鍵 移動　R 原文　E 歸檔　Esc 返回")
f.vdim(204, 290, 940, "86", BLUE)
f.rulers([0, 96, 924, 996, 1824, 1920], [0, 140, 204, 244, 476, 700, 860, 1016, 1080])
f.save("14_record_sidequest.png")

# ===== 15 訊息紀錄 =====
f = new1920("15　紀錄／訊息紀錄", [
    "只列已完整呈現的主角 OS 與系統訊息（含 4 秒 Toast）；未觸發、被取消、沒播完的不提前列出。新的在上。",
    "暫停選單的「訊息紀錄」打開的是同一頁。只重讀文字，不重播語音、不重發獎勵。"])
tabs5(f, "紀錄", dots=())
x = sub_row(f, REC, "訊息紀錄"); keycap(f, x, 162, "C／View")
x = 96
f.T(96, 214, "", 1)
msgs = [("OS", "主角的一句反應（一行顯示，過長截斷）"), ("系統", "[系統] 線索已連結。"), ("OS", "主角的一句反應"), ("系統", "[系統] 前方為單向通路；通過後無法沿原路返回。"),
        ("OS", "主角的一句反應"), ("系統", "[系統] 因果不成立。"), ("OS", "主角的一句反應"), ("系統", "[系統] 此處已安定")]
x = chip(f, 96, 204, 84, "全部", True); x = chip(f, x, 204, 84, "OS"); x = chip(f, x, 204, 84, "系統")
btn(f, 760, 204, 924, 244, "第三幕 ▼", 24)
for i, (k, t) in enumerate(msgs):
    y = 264 + i * 86
    if i == 0: f.R(88, y - 6, 932, y + 84, outline=FOCUS, width=5)
    f.R(96, y, 924, y + 78, fill=CARD, outline=LINE, width=2)
    btn(f, 108, y + 19, 188, y + 59, k, 22)
    f.T(204, y + 6, t[:22] + ("…" if len(t) > 22 else ""), 26); f.T(204, y + 42, "○○室", 22, fill=MID)
pager(f, 96, 924, "第 1 頁／4")
f.T(996, 140, "主角 OS", 34, "Bold"); f.T(1824, 160, "第三幕・○○室", 24, fill=GREY, anchor="rm")
f.R(996, 204, 1824, 520, fill=CARD, outline=LINE, width=2)
bars(f, 1020, 236, [760, 720, 520], gap=44)
f.T(1020, 400, "（全文，28 px，行寬 ≤ 920）", 24, fill=GREY)
f.T(996, 556, "當時在看的東西", 24, "Bold", fill=MID)
f.R(996, 592, 1824, 680, fill=CARD, outline=LINE); f.T(1016, 636, "短標題 3（○○室）", 26, anchor="lm")
btn(f, 1604, 612, 1804, 660, "閱讀原文", 24)
hint(f, "方向鍵 移動　R 原文　C 子頁　Esc 返回")
f.vdim(264, 342, 940, "78", BLUE)
f.rulers([0, 96, 204, 924, 996, 1824, 1920], [0, 140, 204, 264, 342, 520, 592, 680, 1016, 1080])
f.save("15_record_log.png")

# ===== 16 專用板：空間剖面 =====
f = new1920("16　專用板範本①：空間剖面（R30，不用三格）", [
    "專用板只換右頁的「放置區」，左頁候選卡、焦點、原文、提交與錯誤語法都不變；子分頁列改成專用板名稱，由房間入口直接帶入。",
    "把來源放到剖面上的樓段後，再按一次 E 由玩家親手落下紅筆劃除線與狀態；第五組放好後只剩一條細維修線。把已放的來源拿起來，紅線與狀態一起收回，提交前都能改。",
    "右側並排同方向的震前／震後快照（保留基準刻度）；三個查看方向切換。任何時候離開都保留已放的來源。"])
tabs5(f, "調查"); cand_grid(f, focus=0, ghost=3, titles={k: f"來源 {k}" for k in range(1, 9)})
board_head(f, "題目：五點重建（○○室）", "專用板：空間剖面")
f.R(996, 264, 1316, 940, fill=CARD, outline=LINE, width=2)
f.T(1156, 282, "1F–50F 垂直剖面", 22, "Bold", anchor="mm")
for i in range(11):
    y = 304 + i * 60; f.L([(1006, y), (1030, y)], fill=LINE, width=2); f.T(1034, y, f"{max(1, 50 - i * 5)}F", 16, fill=GREY, anchor="lm")
zones = [(340, "樓段 A", "外牆逃生路：斷"), (470, "樓段 B", "主撤離門：從內焊死"), (600, "樓段 C", None), (720, "樓段 D", None), (840, "樓段 E", None)]
for i, (y, n, st) in enumerate(zones):
    if i == 2: f.R(1078, y - 8, 1310, y + 60, outline=FOCUS, width=6)
    elif st is None: f.R(1082, y - 4, 1306, y + 56, outline=(120, 170, 235), width=3)
    f.R(1086, y, 1302, y + 52, fill=(250, 248, 240) if st else PAPER, outline=LINE)
    f.T(1096, y + 26, n, 22, "Bold", anchor="lm")
    if st:
        f.L([(1090, y + 40), (1298, y + 12)], fill=RED, width=5)
        f.T(1330, y + 26, "", 1)
f.L([(1074, 300), (1074, 930)], fill=(150, 150, 150), width=2)
x = chip(f, 1340, 264, 96, "正面", True); x = chip(f, x, 264, 96, "側面"); chip(f, x, 264, 96, "背面")
for i, n in enumerate(["震前", "震後"]):
    xx = 1340 + i * 246
    photo(f, xx, 320, xx + 234, 500, n, 22)
    for k in range(6): f.L([(xx, 320 + k * 30), (xx + 10, 320 + k * 30)], fill=RED, width=2)
f.T(1340, 524, "樓段 C（焦點）", 28, "Bold"); f.T(1340, 566, "尚未放來源", 24, fill=GREY)
f.T(1340, 620, "已放", 24, "Bold", fill=MID)
f.T(1340, 656, "A　外牆逃生路：斷", 24); f.T(1340, 692, "B　主撤離門：從內焊死", 24)
btn(f, 1340, 760, 1560, 808, "閱讀原頁", 24)
f.T(1340, 836, "拿起已放的來源＝紅線一起收回", 22, fill=GREY)
submit(f, 892, "提交比對")
hint(f, "方向鍵 選樓段　E 放上／落筆　R 原文　Esc 返回")
f.hdim(996, 1316, 952, "剖面 320"); f.vdim(264, 940, 984, "676")
f.rulers([0, 96, 924, 996, 1316, 1824, 1920], [0, 200, 264, 320, 500, 940, 1016, 1080])
f.save("16_board_section.png")

# ===== 17 專用板：簽名疊合 =====
f = new1920("17　專用板範本②：簽名疊合（R29）", [
    "基準是 R21 排程上已保存的原簽名（淡色疊片）；玩家在放大的簽核頁上描出三個共同筆畫，三筆都鎖定才能提交；結果只顯示「高度一致」。",
    "描線：選錨點 → 按住 E 推搖桿，方向大致對就自動貼著筆畫走並顯示描到幾成，偏太多才停住；滑鼠同樣吸附。輔助模式改成點起點、再點終點；低動態改靜態並排，不自動標筆畫。",
    "下方切換三個月份的頁（頁碼、月份留在旁邊）；系統不自動描字，也不使用主角此刻新寫的字。"])
tabs5(f, "調查"); cand_grid(f, focus=0, titles={1: "簽核頁・月份一", 2: "簽核頁・月份二", 3: "簽核頁・月份三", 4: "排程簽名", 5: "短標題 5", 6: "短標題 6", 7: "短標題 7", 8: "短標題 8"})
board_head(f, "題目：三份簽名（○○室）", "專用板：簽名疊合")
f.R(996, 264, 1824, 624, fill=(252, 250, 244), outline=LINE, width=2)
f.T(1012, 276, "簽核頁・月份一（第 3 頁）　放大 150%", 22, fill=GREY)
def sig(dx, dy, col, w):
    pts = [(1080 + k * 9 + dx, 450 + dy + 60 * math.sin(k * 0.35) * math.exp(-((k - 40) / 38) ** 2) + 22 * math.sin(k * 1.3)) for k in range(76)]
    f.L(pts, fill=col, width=w)
sig(10, 8, (200, 196, 186), 6); sig(0, 0, INK, 3)
for i, (cx, cy, st) in enumerate([(1150, 420, "lock"), (1420, 470, "trace"), (1650, 440, "none")]):
    if st == "trace":
        f.E(cx - 34, cy - 34, cx + 34, cy + 34, outline=FOCUS, width=5)
        f.L([(cx - 20, cy + 6), (cx + 10, cy - 18), (cx + 40, cy - 6)], fill=BLUE, width=5)
    badge(f, cx, cy, str(i + 1), BLUE if st != "none" else (150, 150, 150))
    if st == "lock": f.T(cx, cy - 46, "已鎖定", 20, "Bold", fill=BLUE, anchor="mm")
f.T(1012, 590, "淡色＝基準簽名（R21 已保存）", 22, fill=GREY)
f.R(1380, 516, 1470, 544, fill=(255, 255, 255)); f.T(1425, 530, "描到 60%", 20, "Bold", fill=FOCUS, anchor="mm")
btn(f, 1640, 580, 1810, 614, "放大 ＋／－", 20)
for i in range(3):
    xx = 996 + i * 284
    if i == 0: f.R(xx - 6, 650, xx + 266, 812, outline=FOCUS, width=4)
    photo(f, xx, 656, xx + 260, 776, "", 1); f.T(xx + 8, 782, f"月份{'一二三'[i]}・第 {3 + i} 頁", 22)
f.T(996, 850, "三筆都鎖定後顯示：系統　高度一致", 24, fill=GREY)
submit(f, 892, "提交核對")
f.T(996, 916, "已鎖定 1／3 筆", 24, "Bold", fill=MID, anchor="lm")
hint(f, "方向鍵 選錨點　按住 E＋搖桿 描線　R 原文　Esc 返回")
f.vdim(264, 624, 984, "360")
f.rulers([0, 96, 924, 996, 1824, 1920], [0, 200, 264, 624, 656, 812, 1016, 1080])
f.save("17_board_signature.png")

# ===== 18 支軌＋未定位列 =====
f = new1920("18　時序軌：支軌（2 格）與未定位列", [
    "支軌兩格，承載角色背景與可選關聯；提交與錯誤語法同主軌。軌位依進度開放，不同時全部出現。",
    "未定位列：碎片自動落入，不能拖出、也不能拖進來；嘗試時平滑彈回，不扣資源、不顯示「因果不成立」。標題只描述資料，不寫歸屬。",
    "未定位列不在焦點順序的放置目標裡；焦點可停上去讀原文。R25 進房時才展開。"])
tabs5(f, "調查"); cand_grid(f, focus=3); puzzle_head(f); detail(f)
slots(f, y=572, h=200, filled={0: 2}, labels=("背景", "關聯"))
submit(f, 724)
f.T(1580, 700, "", 1)
f.R(996, 812, 1824, 940, fill=(242, 238, 228), outline=LINE, width=2)
f.T(1012, 824, "未定位 · 同一夜？", 26, "Bold")
f.T(1804, 828, "不能放入／拖出", 22, fill=GREY, anchor="ra")
for i in range(2):
    xx = 1012 + i * 300
    f.R(xx, 864, xx + 284, 928, fill=CARD, outline=LINE); f.T(xx + 14, 896, f"碎片 {'AB'[i]}　殘缺格式", 24, anchor="lm")
hint(f, "方向鍵 移動　E 拿起　R 原文　Esc 返回")
f.vdim(572, 772, 984, "200"); f.vdim(812, 940, 1840, "128")
f.rulers([0, 96, 924, 996, 1540, 1824, 1920], [0, 572, 772, 812, 940, 1016, 1080])
f.save("18_branch_track.png")

# ===== 19 終軌 =====
f = new1920("19　時序軌：R31 終軌（1 格）", [
    "前兩格開啟時已就位、鎖定不能動；只剩一格。沒有三個說法、沒有提交鈕：放手即成立，只顯示「線索已連結。」，無音效、無確認框。",
    "拖曳阻尼為一般的 1.8 倍，但游標移動距離不增加。手把／鍵盤或停用拖曳時：選卡後按住 E 2.0 秒。其他卡放入只回彈，不公布答案。",
    "這一步鎖住「選題」與子頁（變灰、焦點不停），避免最關鍵時切走；Tab 仍可關筆記本離開，回來時停在同一格。"])
tabs5(f, "調查"); cand_grid(f, focus=0, ghost=2, titles={1: "短標題 1", 2: "內控帳號權限", 3: "短標題 3", 4: "短標題 4", 5: "短標題 5", 6: "短標題 6", 7: "短標題 7", 8: "短標題 8"})
puzzle_head(f)
f.R(1664, 136, 1824, 184, fill=(228, 224, 214), outline=FAINT, width=2); f.T(1744, 160, "選題（鎖定）", 22, fill=(160, 156, 146), anchor="mm")
xx = 996
for n in ["時序軌", "人物板"]:
    f.R(xx, 200, xx + 150, 244, fill=(228, 224, 214), outline=FAINT); f.T(xx + 75, 222, n, 26, fill=(160, 156, 146), anchor="mm"); xx += 160
f.R(1316, 196, 1440, 248, fill=PAPER); f.T(1330, 222, "這一步鎖定", 22, fill=GREY, anchor="lm")
f.T(996, 270, "最後一格", 32, "Bold")
labs = ["人口展示表", "交易簽核", ""]
for i in range(3):
    xx = 996 + i * 284; y = 360
    if i < 2:
        f.R(xx, y, xx + 260, y + 260, fill=(232, 228, 218), outline=LINE, width=3)
        photo(f, xx + 10, y + 10, xx + 250, y + 196, "", 1); f.T(xx + 16, y + 210, labs[i], 26, "Bold")
        f.P([(xx + 220, y), (xx + 260, y), (xx + 260, y + 40)], fill=MID, outline=LINE)
    else:
        f.R(xx - 10, y - 10, xx + 270, y + 270, outline=FOCUS, width=6)
        f.R(xx, y, xx + 260, y + 260, outline=LINE, width=3); f.T(xx + 130, y + 130, "空格", 26, fill=(140, 140, 140), anchor="mm")
fx, fy = 1560, 520
f.R(fx + 8, fy + 8, fx + 268, fy + 121, fill=SHADOW); card2(f, fx, fy, 260, 113, "內控帳號權限", s=0.65)
f.T(996, 680, "按住 E", 26, "Bold")
f.R(1100, 668, 1500, 692, outline=LINE, width=2); f.R(1100, 668, 1300, 692, fill=FOCUS)
f.T(1516, 680, "1.0／2.0 秒（放開＝取消）", 24, fill=MID, anchor="lm")
f.T(996, 740, "放手後：[系統] 線索已連結。", 24, fill=GREY)
hint(f, "按住 E 放下　Esc 取消")
f.vdim(360, 620, 984, "260")
f.rulers([0, 96, 924, 996, 1824, 1920], [0, 270, 360, 620, 680, 1016, 1080])
f.save("19_final_track.png")

# ===== 20 提交回饋 =====
f = new1920("20　提交失敗：訊息與焦點", [
    "提交後判定失敗：訊息寫在提交鈕左邊，焦點留在提交鈕，卡片原地不動、不標哪一格錯、不扣資源；改完再按一次即可。",
    "三種訊息：格子沒放滿＝[系統] 缺少環節。　排法不成立＝[系統] 因果不成立。　說法不對＝[系統] 來源不支持這個說法。",
    "格子沒放滿時提交鈕照樣能按（§3.4 焦點不停在停用元件，變灰會讓玩家找不到原因），旁邊一直顯示「已放 X／3 格」。訊息同時寫入訊息紀錄。"])
tabs5(f, "調查"); cand_grid(f, focus=-1); puzzle_head(f); detail(f, title="短標題 3")
slots(f, filled={0: 1, 1: 2, 2: 4}); submit(f)
f.R(1614, 842, 1834, 910, outline=FOCUS, width=6)
f.T(1600, 876, "[系統] 因果不成立。", 26, "Bold", anchor="rm"); f.T(996, 876, "已放 3／3 格", 24, fill=GREY, anchor="lm")
hint(f, "方向鍵 移動　E 提交　R 原文　Esc 返回")
f.rulers([0, 96, 924, 996, 1624, 1824, 1920], [0, 572, 832, 852, 900, 1016, 1080])
f.save("20_submit_fail.png")

f = new1920("21　提交成功：閉合與下一步", [
    "成立時三格之間畫上閉合連線，顯示 [系統] 線索已連結。；有說法的題目先播原結論。不出現分數、星等或煙火。",
    "約 1 秒後這題移到「紀錄／已完成推理」；還有其他已開啟的題目時焦點停在「選題 ▼」，沒有時右頁顯示「目前沒有進行中的題目」。",
    "人物板題目在此播放「劃掉重寫」動畫（0.6 秒停留後灰線劃過）。"])
tabs5(f, "調查"); cand_grid(f, focus=-1); puzzle_head(f); detail(f, title="短標題 3")
slots(f, filled={0: 1, 1: 2, 2: 3})
f.L([(1256, 702), (1280, 702)], fill=INK, width=6); f.L([(1540, 702), (1564, 702)], fill=INK, width=6)
f.L([(1126, 846), (1126, 870), (1694, 870), (1694, 846)], fill=INK, width=4)
f.T(996, 920, "[系統] 線索已連結。", 26, "Bold", anchor="lm")
f.R(1664, 136, 1824, 184, outline=FOCUS, width=5)
f.T(1824, 920, "→ 焦點移到「選題 ▼」", 24, fill=FOCUS, anchor="rm")
hint(f, "E 選下一題　Esc 返回")
f.rulers([0, 96, 924, 996, 1824, 1920], [0, 136, 572, 832, 870, 1016, 1080])
f.save("21_submit_success.png")
print("done")
