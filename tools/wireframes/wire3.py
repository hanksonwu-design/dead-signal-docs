import sys, os, math
from PIL import Image, ImageDraw
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "wire2.py"), encoding="utf-8").read().split("# ================= A")[0]
exec(_src)
SHADOW = (175, 168, 152)

TOPS = ["觀察", "路線", "調查", "訊號庫", "紀錄"]
def tabs5(f, active, dots=("觀察",)):
    x = 96
    for i, n in enumerate(TOPS):
        on = n == active
        f.R(x, 64, x + 150, 120, fill=TABON if on else TABOFF, outline=LINE, width=3 if on else 1)
        f.T(x + 22, 92, str(i + 1), 22, fill=(130, 130, 130), anchor="mm")
        f.T(x + 86, 92, n, 28, "Bold" if on else "Regular", anchor="mm")
        if n in dots: f.E(x + 128, 70, x + 144, 86, fill=RED)
        x += 160
    f.T(1824, 92, "1–5／LB・RB 切換分頁　Tab 關閉", 24, fill=(110, 110, 110), anchor="rm")

def puzzle_head(f, sub="時序軌"):
    f.T(996, 140, "題目：題目標題（○○室）", 30, "Bold")
    f.R(1664, 136, 1824, 184, fill=TABON, outline=LINE, width=2); f.T(1744, 160, "選題 ▼", 26, anchor="mm")
    x = 996
    for n in ["時序軌", "人物板"]:
        on = n == sub
        f.R(x, 200, x + 150, 244, fill=TABON if on else TABOFF, outline=LINE, width=3 if on else 1)
        f.T(x + 75, 222, n, 26, "Bold" if on else "Regular", anchor="mm"); x += 160

def card2(f, x, y, w, h, title, locked=False, sel=False, unread=False, ghost=False, s=1.0):
    if ghost:
        for xx in range(int(x), int(x + w), int(16 * s)): f.L([(xx, y), (xx + 8 * s, y)], fill=LINE, width=2); f.L([(xx, y + h), (xx + 8 * s, y + h)], fill=LINE, width=2)
        for yy in range(int(y), int(y + h), int(16 * s)): f.L([(x, yy), (x, yy + 8 * s)], fill=LINE, width=2); f.L([(x + w, yy), (x + w, yy + 8 * s)], fill=LINE, width=2)
        f.T(x + w / 2, y + h / 2, "（原位置）", 24 * s, fill=(140, 140, 140), anchor="mm"); return
    if sel: f.R(x - 8 * s, y - 8 * s, x + w + 8 * s, y + h + 8 * s, outline=FOCUS, width=max(3, int(6 * s)))
    f.R(x, y, x + w, y + h, fill=CARD, outline=LINE, width=2)
    t = h - 24 * s
    photo(f, x + 12 * s, y + 12 * s, x + 12 * s + t, y + 12 * s + t, "", 1)
    f.R(x + 18 * s, y + 18 * s, x + 50 * s, y + 50 * s, fill=(255, 255, 255), outline=LINE); f.T(x + 34 * s, y + 34 * s, "型", 18 * s, anchor="mm")
    tx = x + t + 28 * s
    f.T(tx, y + 18 * s, title, 28 * s, "Bold")
    f.T(tx, y + 64 * s, "來源房", 24 * s, fill=(90, 90, 90))
    f.T(tx, y + 100 * s, "可證明程度", 24 * s, fill=(90, 90, 90))
    c = 40 * s
    f.P([(x + w - c, y), (x + w, y), (x + w, y + c)], fill=(90, 90, 90) if locked else CARD, outline=LINE)
    if unread: f.E(x + w - 34 * s, y + h - 34 * s, x + w - 14 * s, y + h - 14 * s, fill=RED)

ROWS = [204 + i * 190 for i in range(4)]
COLS = [96, 519]
def cand_grid(f, focus=3, ghost=0, locked=(), unread=(6, 7), mode="本題", page="第 1 頁／2", titles=None):
    f.T(96, 140, "候選卡" if mode == "本題" else "碎片庫", 36, "Bold")
    x = chip(f, 260, 144, 84, "本題", mode == "本題")
    chip(f, x, 144, 84, "全部", mode == "全部")
    x = 556
    for n in ["文件", "照片", "聲音", "物件"]: x = chip(f, x, 144, 84, n)
    k = 0
    for r in ROWS:
        for c in COLS:
            k += 1
            card2(f, c, r, 405, 174, (titles or {}).get(k, f"短標題 {k}"), locked=k in locked, sel=k == focus, unread=k in unread, ghost=k == ghost)
    pager(f, 96, 924, page)

def detail(f, y0=260, title="短標題 3"):
    photo(f, 996, y0, 1316, y0 + 240, "放大照片", 24)
    f.T(1340, y0, title, 32, "Bold")
    f.T(1340, y0 + 50, "來源房：○○室", 24); f.T(1340, y0 + 84, "可證明程度：直接", 24)
    bars(f, 1340, y0 + 130, [460, 400], gap=32)
    f.R(1340, y0 + 194, 1560, y0 + 240, fill=TABON, outline=LINE, width=2); f.T(1450, y0 + 217, "閱讀原文", 26, anchor="mm")

def slots(f, y=572, h=260, filled=(), hi=None, avail=False, labels=("起因", "過程", "對照")):
    for i, n in enumerate(labels):
        x = 996 + i * 284
        f.T(x + 130, y - 22, n, 28, "Bold", anchor="mm")
        if avail and i not in filled: f.R(x - 6, y - 6, x + 266, y + h + 6, outline=(120, 170, 235), width=4)
        if hi == i: f.R(x - 10, y - 10, x + 270, y + h + 10, outline=FOCUS, width=6)
        if i in filled:
            f.R(x, y, x + 260, y + h, fill=CARD, outline=LINE, width=3)
            photo(f, x + 10, y + 10, x + 250, y + h - 64, "", 1); f.T(x + 16, y + h - 50, f"短標題 {filled[i]}", 26, "Bold")
        else:
            f.R(x, y, x + 260, y + h, outline=LINE, width=3); f.T(x + 130, y + h / 2, "空格", 26, fill=(140, 140, 140), anchor="mm")

def submit(f, y=852, label="提交"):
    f.R(1624, y, 1824, y + 48, fill=TABON, outline=LINE, width=2); f.T(1724, y + 24, label, 26, "Bold", anchor="mm")

def new1920(title, legend):
    f = Frame(title, legend=legend); f.spine(); return f

for fn in os.listdir(OUT):
    if fn.endswith(".png"): os.remove(os.path.join(OUT, fn))

# ===== 01 調查：瀏覽 =====
f = new1920("01　調查頁：本題候選卡＋時序軌（1920 × 1080）", [
    "方向鍵／WASD／左搖桿＝移動焦點（左頁到右邊界再按 → 越過書背進右頁）　1–5／LB・RB＝分頁　［ ］／LT・RT＝翻頁",
    "右頁頂端固定顯示「題目」；左頁「本題」只列該題候選（含誘答卡），切「全部」才是整個碎片庫，並出現「第一幕 ▼」跳頁。",
    "放下卡片時不判定對錯，按「提交」才判定；格子內的卡可再拿起替換。每頁 8 張（2 × 4，卡片 405 × 174）。"])
tabs5(f, "調查"); cand_grid(f); puzzle_head(f); detail(f)
slots(f, filled={0: 1}); f.T(996, 876, "已放 1／3 格", 24, fill=(110, 110, 110), anchor="lm"); submit(f)
hint(f, "方向鍵 移動　E 拿起　Esc 返回")
f.hdim(96, 924, 128, "左頁 828"); f.hdim(996, 1824, 128, "右頁 828")
f.hdim(96, 501, 386, "405", BLUE); f.vdim(204, 378, 512, "174", BLUE); f.hdim(108, 258, 196, "150", BLUE)
f.hdim(996, 1256, 842, "260"); f.vdim(572, 832, 984, "260"); f.vdim(260, 500, 984, "240")
f.rulers([0, 64, 96, 501, 924, 996, 1316, 1824, 1920], [0, 64, 120, 188, 204, 244, 260, 378, 572, 832, 948, 1016, 1080])
f.save("01_investigation.png")

# ===== 02 拿起中 =====
f = new1920("02　調查頁：拿起卡片之後（鍵盤／手把）", [
    "按 E 拿起後，焦點自動跳到右頁第一個空格；←／→ 在可放的格子間移動（淡藍框＝可放），E 放下，Esc 取消並回到原卡。",
    "拿起期間左頁原位置留虛線框；分頁與翻頁暫停，避免手滑切走。滑鼠可直接拖曳，吸附區為格子的 1.25 倍。"])
tabs5(f, "調查"); cand_grid(f, focus=0, ghost=3); puzzle_head(f); detail(f)
slots(f, filled={0: 1}, hi=1, avail=True)
# floating card
fx, fy = 1300, 650
f.R(fx + 10, fy + 10, fx + 10 + 300, fy + 10 + 130, fill=SHADOW)
card2(f, fx, fy, 300, 130, "短標題 3", s=0.75)
f.T(996, 876, "拿起：短標題 3", 24, "Bold", fill=FOCUS, anchor="lm"); submit(f)
hint(f, "←→ 選格　E 放下　Esc 取消")
f.rulers([0, 96, 924, 996, 1824, 1920], [0, 204, 572, 832, 1016, 1080])
f.save("02_picking.png")

# ===== 03 選題 =====
f = new1920("03　選題：切換正在進行的推理", [
    "從房間入口進入會直接帶入該題；平常按 B 打開調查頁時停在上次的題目。列表只列已開啟的題目，不顯示總題數或完成率。",
    "已完成的題目不在這裡，改到「5 紀錄」回看。"])
tabs5(f, "調查"); cand_grid(f, focus=0); puzzle_head(f); detail(f); slots(f, filled={0: 1}); submit(f)
ov = Image.new("RGBA", f.im.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
od.rectangle([f.OX + 40, f.OY + 128, f.OX + 1880, f.OY + 1040], fill=(30, 26, 20, 120))
f.im = Image.alpha_composite(f.im.convert("RGBA"), ov).convert("RGB"); f.d = ImageDraw.Draw(f.im)
f.R(1664, 136, 1824, 184, fill=TABON, outline=FOCUS, width=4); f.T(1744, 160, "選題 ▲", 26, anchor="mm")
f.R(1224, 192, 1824, 640, fill=CARD, outline=LINE, width=2)
items = [("題目標題（○○室）", "目前・已放 1 格"), ("題目標題（△△室）", "未開始"), ("題目標題（□□走廊）", "已放 2 格"), ("題目標題（××室）", "未開始")]
for i, (a, b) in enumerate(items):
    y = 208 + i * 104
    if i == 2: f.R(1232, y - 4, 1816, y + 92, outline=FOCUS, width=5)
    f.T(1252, y + 10, a, 28, "Bold"); f.T(1252, y + 52, b, 24, fill=(100, 100, 100))
    if i < 3: f.L([(1240, y + 96), (1808, y + 96)], fill=(210, 205, 195), width=1)
hint(f, "↑↓ 選題　E 切換　Esc 關閉")
f.hdim(1224, 1824, 652, "600"); f.vdim(208, 304, 1840, "104", BLUE)
f.rulers([0, 996, 1224, 1824, 1920], [0, 136, 192, 640, 1080])
f.save("03_choose_puzzle.png")

# ===== 04 文件覆層 =====
f = new1920("04　文件閱讀：蓋在當前頁上的覆層（不切換分頁）", [
    "從任何頁的「閱讀原文」打開，底下的頁維持原狀；左原件、右轉錄（欄寬 760，規格 680–920），內文 28 px、行高 1.5。",
    "頂端顯示從哪裡打開；Esc 回到原卡並保持焦點。多頁文件用［ ］換頁，只顯示頁碼，不顯示已讀比例。閱讀時停表。"])
tabs5(f, "調查"); cand_grid(f); puzzle_head(f); detail(f); slots(f, filled={0: 1})
ov = Image.new("RGBA", f.im.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
od.rectangle([f.OX, f.OY, f.OX + 1919, f.OY + 1079], fill=(20, 18, 14, 170))
f.im = Image.alpha_composite(f.im.convert("RGBA"), ov).convert("RGB"); f.d = ImageDraw.Draw(f.im)
f.R(80, 72, 1840, 1024, fill=PAPER, outline=LINE, width=3); f.R(948, 72, 972, 1024, fill=(215, 208, 192))
f.T(96, 84, "← 返回：短標題 3（調查・時序軌）", 24, fill=(100, 100, 100))
photo(f, 96, 132, 924, 940, "原件近景（可放大）", 28)
f.T(1030, 132, "文件標題", 36, "Bold"); f.T(1030, 188, "來源：○○室・紙本", 24, fill=(90, 90, 90))
y = 244
for i in range(15):
    if i == 7:
        f.R(1030, y - 4, 1120, y + 32, fill=(255, 255, 255), outline=RED, width=2); f.T(1075, y + 14, "推測", 22, "Bold", fill=RED, anchor="mm")
        f.R(1132, y + 6, 1790, y + 26, fill=(205, 200, 188))
    else: f.R(1030, y + 6, 1030 + (760 if i % 5 != 4 else 420), y + 26, fill=(205, 200, 188))
    y += 42
f.R(96, 956, 300, 1008, outline=LINE, fill=TABON); f.T(198, 982, "［  上一頁", 26, anchor="mm")
f.T(510, 982, "第 2 頁／3", 26, "Bold", anchor="mm")
f.R(720, 956, 924, 1008, outline=LINE, fill=TABON); f.T(822, 982, "下一頁  ］", 26, anchor="mm")
f.T(1030, 982, "原圖／轉錄並排　E 放大原件　Esc 返回", 26, anchor="lm")
f.hdim(1030, 1790, 230, "轉錄欄 760")
f.rulers([0, 80, 96, 924, 1030, 1790, 1840, 1920], [0, 72, 132, 940, 1024, 1080])
f.save("04_document_overlay.png")

# ===== 05 人物板 =====
f = new1920("05　調查頁：人物板", [
    "線型：實線＝可驗證　雙線＝兩個獨立來源　點線＝記憶中未證實　斷線＝已推翻（留淡痕）　開放端點＝對象未知",
    "拿起卡片後焦點跳到可放的頭像或空欄位；放下不判定，整張按「提交」才判定。被推翻的欄位劃掉重寫，舊字仍可辨識。"])
tabs5(f, "調查"); cand_grid(f, focus=2); puzzle_head(f, "人物板")
nodes = {"A": (1100, 336), "B": (1400, 326), "C": (1700, 336), "D": (1250, 486), "E": (1580, 492)}
def ln(a, b, kind):
    (x0, y0), (x1, y1) = nodes[a], nodes[b]
    if kind == "solid": f.L([(x0, y0), (x1, y1)], fill=INK, width=3)
    elif kind == "double": f.L([(x0, y0 - 4), (x1, y1 - 4)], fill=INK, width=2); f.L([(x0, y0 + 4), (x1, y1 + 4)], fill=INK, width=2)
    elif kind == "dot":
        for k in range(0, 18, 2): f.L([(x0 + (x1 - x0) * k / 18, y0 + (y1 - y0) * k / 18), (x0 + (x1 - x0) * (k + 1) / 18, y0 + (y1 - y0) * (k + 1) / 18)], fill=INK, width=3)
    elif kind == "broken":
        f.L([(x0, y0), (x0 + (x1 - x0) * .42, y0 + (y1 - y0) * .42)], fill=(170, 170, 170), width=3)
        f.L([(x0 + (x1 - x0) * .58, y0 + (y1 - y0) * .58), (x1, y1)], fill=(170, 170, 170), width=3)
ln("A", "B", "solid"); ln("B", "C", "double"); ln("A", "D", "dot"); ln("D", "E", "broken"); ln("B", "E", "solid")
f.L([(1700, 336), (1800, 430)], fill=INK, width=3); f.E(1792, 422, 1808, 438, outline=INK, width=3, fill=PAPER)
for k, (x, y) in nodes.items():
    if k == "D": f.R(x - 64, y - 74, x + 64, y + 84, outline=FOCUS, width=6)
    f.R(x - 56, y - 66, x + 56, y + 70, fill=CARD, outline=LINE, width=2)
    if k == "E": f.T(x, y - 8, "?", 56, "Bold", fill=(120, 120, 120), anchor="mm")
    else: photo(f, x - 46, y - 56, x + 46, y + 26, "", 1)
    f.T(x, y + 48, "?" if k == "E" else f"人物 {k}", 24, "Bold", anchor="mm")
f.R(996, 584, 1824, 904, fill=CARD, outline=LINE, width=2)
f.T(1016, 596, "人物 D", 34, "Bold")
f.T(1016, 656, "欄位一", 26, "Bold", fill=(90, 90, 90)); f.T(1160, 656, "已填入的內容（來源卡）", 28)
v = "主角原本的敘述"
f.T(1016, 720, "欄位二", 26, "Bold", fill=(90, 90, 90)); f.T(1160, 720, v, 28, fill=(120, 120, 120))
f.L([(1156, 740), (1160 + f.tw(v, 28) + 6, 738)], fill=(130, 130, 130), width=3); f.T(1160, 764, "被證據改寫後的內容", 28, "Bold")
f.T(1016, 832, "欄位三", 26, "Bold", fill=(90, 90, 90))
for xx in range(1160, 1780, 20): f.L([(xx, 866), (xx + 10, 866)], fill=LINE, width=2)
f.T(1170, 832, "空欄", 24, fill=(140, 140, 140))
submit(f, 916, "提交人物板")
hint(f, "方向鍵 移動　E 拿起　Esc 返回")
f.vdim(260, 570, 984, "關係圖 310"); f.vdim(584, 904, 1836, "欄位 320")
f.rulers([0, 96, 924, 996, 1160, 1824, 1920], [0, 204, 260, 570, 584, 904, 964, 1016, 1080])
f.save("05_people.png")

# ===== 06 結論選擇 =====
f = new1920("06　時序軌：三格排妥後選結論，再提交", [
    "三格都有卡後，右頁上半由詳情換成三個說法；下方保留一行選中卡片，可隨時「閱讀原文」回查。說法順序固定，不標正解。",
    "提交後才判定：排法或說法不成立時顯示對應系統訊息，卡片留在格內可再調整，不扣資源。R31 終軌沒有這一步。"])
tabs5(f, "調查"); cand_grid(f, focus=0, locked=()); puzzle_head(f)
f.T(996, 262, "這三張卡說明了什麼？", 32, "Bold")
for i in range(3):
    y = 300 + i * 76; sel = i == 1
    f.R(996, y, 1824, y + 68, fill=TABON if sel else CARD, outline=FOCUS if sel else LINE, width=6 if sel else 2)
    f.E(1016, y + 20, 1044, y + 48, outline=INK, width=3, fill=INK if sel else CARD)
    f.T(1064, y + 34, f"說法{'一二三'[i]}：一句完整的推論（≤ 30 字）", 28, anchor="lm")
f.T(996, 566, "選中卡片：短標題 1", 24, "Bold", fill=(90, 90, 90), anchor="lm")
f.R(1260, 546, 1440, 586, fill=TABON, outline=LINE); f.T(1350, 566, "閱讀原文", 24, anchor="mm")
slots(f, y=640, h=200, filled={0: 1, 1: 2, 2: 3})
submit(f, 860); f.T(996, 884, "[系統] 來源不支持這個說法。（提交後才出現）", 24, fill=(110, 110, 110), anchor="lm")
hint(f, "↑↓ 選說法　E 確認　Esc 返回")
f.vdim(300, 368, 984, "68"); f.vdim(640, 840, 984, "200")
f.rulers([0, 96, 924, 996, 1824, 1920], [0, 260, 310, 548, 640, 840, 908, 1016, 1080])
f.save("06_conclusion.png")

# ===== 07 紀錄 =====
f = new1920("07　紀錄：已完成的推理與人物板改寫", [
    "取代原本調查板的「已鎖定」頁籤：左頁列已完成的題目（依幕次），右頁重現當時的排法、選定的說法與改寫前後。",
    "唯讀，不能拖動；「閱讀原文」照樣以覆層打開。"])
tabs5(f, "紀錄", dots=())
f.T(96, 140, "已完成的推理", 36, "Bold")
f.R(620, 144, 760, 184, fill=TABON, outline=LINE, width=2); f.T(690, 164, "第一幕 ▼", 24, anchor="mm")
for i in range(8):
    y = 204 + i * 94
    if i == 1: f.R(88, y - 6, 932, y + 92, outline=FOCUS, width=5)
    f.R(96, y, 924, y + 86, fill=CARD, outline=LINE, width=2)
    f.T(120, y + 10, f"題目標題 {i + 1}", 28, "Bold"); f.T(120, y + 50, "○○室・" + ("時序軌" if i % 3 else "人物板"), 24, fill=(90, 90, 90))
    f.P([(884, y), (924, y), (924, y + 40)], fill=(90, 90, 90), outline=LINE)
pager(f, 96, 924, "第 1 頁／2")
f.T(996, 140, "題目標題 2", 34, "Bold"); f.T(1824, 160, "第一幕・○○室", 24, fill=(100, 100, 100), anchor="rm")
slots(f, y=236, h=200, filled={0: 1, 1: 2, 2: 3})
f.T(996, 466, "選定的說法", 24, "Bold", fill=(90, 90, 90))
f.R(996, 500, 1824, 560, fill=CARD, outline=LINE, width=2); f.T(1016, 530, "說法二：一句完整的推論", 28, anchor="lm")
f.T(996, 600, "人物板改寫（本題相關）", 24, "Bold", fill=(90, 90, 90))
for i, n in enumerate(["改寫前", "改寫後"]):
    x = 996 + i * 420
    f.R(x, 636, x + 408, 900, fill=CARD, outline=LINE, width=2); f.T(x + 16, 648, n, 26, "Bold")
    if i == 0:
        t = "主角原本的敘述"; f.T(x + 16, 700, t, 28, fill=(120, 120, 120)); f.L([(x + 12, 720), (x + 20 + f.tw(t, 28), 718)], fill=(130, 130, 130), width=3)
    else: f.T(x + 16, 700, "被證據改寫後的內容", 28, "Bold")
    bars(f, x + 16, 760, [360, 300], gap=34)
hint(f, "方向鍵 移動　E 閱讀原文　Esc 返回")
f.vdim(204, 290, 940, "86", BLUE)
f.rulers([0, 96, 924, 996, 1404, 1824, 1920], [0, 204, 236, 436, 500, 560, 636, 900, 1016, 1080])
f.save("07_record.png")

# ===== 08 觀察 =====
f = new1920("08　觀察頁：現場原件的觀察紀錄", [
    "左頁一頁 8 列，每列 828 × 86；狀態以文字＋圖形標示（○ 已讀摘記　◐ 待核對　● 已核對）。不顯示內部 OBS 編號、總數或收集率。",
    "右頁：原件近景（原圖／轉錄切換）＋已讀摘記；只有三組故事觀察出現兩欄來源比對。核對結果只由現場檢查寫入。"])
tabs5(f, "觀察", dots=())
f.T(96, 140, "觀察", 36, "Bold")
f.R(244, 144, 384, 184, fill=TABON, outline=LINE, width=2); f.T(314, 164, "第四幕 ▼", 24, anchor="mm")
x = 400
for n, w in [("全部", 84), ("待核對", 112), ("已核對", 112)]: x = chip(f, x, 144, w, n, n == "全部")
sts = ["● 已核對", "◐ 待核對", "○ 已讀摘記", "● 已核對", "◐ 待核對", "○ 已讀摘記", "◐ 待核對", "● 已核對"]
for i, st in enumerate(sts):
    y = 204 + i * 94
    if i == 1: f.R(88, y - 6, 932, y + 92, outline=FOCUS, width=5)
    f.R(96, y, 924, y + 86, fill=CARD, outline=LINE, width=2)
    photo(f, 106, y + 8, 176, y + 78, "", 1)
    f.T(196, y + 8, f"物件名稱 {i + 1}", 28, "Bold"); f.T(196, y + 48, "實讀來源：○○室・紙本", 24, fill=(90, 90, 90))
    f.R(744, y + 21, 912, y + 65, fill=TABON, outline=LINE); f.T(828, y + 43, st, 24, anchor="mm")
    if i == 4: f.E(704, y + 33, 724, y + 53, fill=RED)
pager(f, 96, 924, "第 1 頁／2")
photo(f, 996, 140, 1824, 460, "原件近景", 26)
chip(f, 1640, 152, 80, "原圖", True, 36); chip(f, 1724, 152, 88, "轉錄", False, 36)
f.T(996, 484, "物件名稱 2", 34, "Bold"); f.T(1824, 504, "◐ 待核對", 26, "Bold", anchor="rm")
f.T(996, 544, "已讀摘記", 24, "Bold", fill=(90, 90, 90)); bars(f, 996, 580, [800, 760, 520])
f.T(996, 704, "來源比對（僅三組故事觀察）", 24, "Bold", fill=(90, 90, 90))
for i, n in enumerate(["本人請求", "實際處理"]):
    x = 996 + i * 420
    f.R(x, 740, x + 408, 932, fill=CARD, outline=LINE, width=2); f.T(x + 16, 752, n, 26, "Bold"); bars(f, x + 16, 800, [360, 300], gap=34)
hint(f, "方向鍵 移動　E 閱讀原文　Esc 返回")
f.vdim(204, 290, 940, "86", BLUE); f.vdim(140, 460, 984, "320")
f.rulers([0, 96, 196, 744, 924, 996, 1824, 1920], [0, 140, 204, 290, 460, 740, 932, 1016, 1080])
f.save("08_observation.png")

# ===== 09 訊號庫 =====
f = new1920("09　訊號庫：清單＋詳情（紙上不放播放鍵）", [
    "每列只顯示：類型圖示、訊號名稱、一行描述、取得地點／來源類型；不顯示適用對象或正確答案，不提供「可用」篩選。",
    "空白訊號＝等寬虛線框、無名稱無波形，只留來源錨點。原件查聽只能在現場通電設備進行。"])
tabs5(f, "訊號庫", dots=())
f.T(96, 140, "訊號庫", 36, "Bold")
f.R(244, 144, 404, 184, fill=TABON, outline=LINE, width=2); f.T(324, 164, "最近取得 ▼", 24, anchor="mm")
x = 420
for n in ["全部", "人聲", "設備", "脈衝", "未解"]: x = chip(f, x, 144, 84, n, n == "全部")
for i in range(6):
    y = 204 + i * 124
    if i == 0: f.R(88, y - 8, 932, y + 128, outline=FOCUS, width=6)
    if i == 3:
        for xx in range(96, 924, 20): f.L([(xx, y), (xx + 10, y)], fill=LINE, width=2); f.L([(xx, y + 120), (xx + 10, y + 120)], fill=LINE, width=2)
        f.L([(96, y), (96, y + 120)], fill=LINE, width=2); f.L([(924, y), (924, y + 120)], fill=LINE, width=2)
        f.T(248, y + 46, "（空白訊號）○○室・證物錨點", 24, fill=(140, 140, 140)); continue
    f.R(96, y, 924, y + 120, fill=CARD, outline=LINE, width=2); f.R(108, y + 12, 228, y + 108, fill=(255, 255, 255), outline=LINE)
    f.L([(116 + k * 4, y + 60 + 30 * math.sin(k * (0.6 + i * 0.2)) * (1 - abs(k - 13) / 14)) for k in range(27)], fill=INK, width=2)
    f.T(248, y + 12, f"訊號名稱 {i + 1}", 28, "Bold"); f.T(248, y + 52, "一段對訊號本身的描述（一行）", 24); f.T(248, y + 84, "取得地點・來源類型", 24, fill=(90, 90, 90))
    if i == 1: f.E(890, y + 16, 906, y + 32, fill=RED)
pager(f, 96, 924, "第 1 頁／2")
f.R(996, 140, 1824, 356, fill=CARD, outline=LINE, width=2)
f.L([(1016 + k * 6, 248 + 80 * math.sin(k * 0.45) * math.exp(-((k - 66) / 40) ** 2)) for k in range(132)], fill=INK, width=3)
f.T(1004, 148, "波形（靜態圖）", 24, fill=(110, 110, 110))
f.T(996, 380, "訊號名稱 1", 34, "Bold"); f.T(996, 432, "類型：人聲　取得：○○室・錄音檔", 24)
f.T(996, 480, "描述", 24, "Bold", fill=(90, 90, 90)); bars(f, 996, 516, [800, 780, 600])
f.T(996, 640, "聲證回想（已聽內容的筆記，主觀聽覺）", 24, "Bold", fill=(90, 90, 90)); bars(f, 996, 676, [760, 640])
f.R(996, 780, 1276, 836, fill=TABON, outline=LINE, width=2); f.T(1136, 808, "回想已聽內容", 26, anchor="mm")
f.T(1296, 808, "原件查聽需到現場通電設備", 24, fill=(110, 110, 110), anchor="lm")
hint(f, "方向鍵 移動　E 回想　Esc 返回")
f.vdim(204, 324, 940, "120", BLUE); f.vdim(140, 356, 984, "216")
f.rulers([0, 96, 248, 924, 996, 1276, 1824, 1920], [0, 140, 204, 324, 356, 780, 836, 1016, 1080])
f.save("09_signals.png")

# ===== 10 1280 單頁 =====
f = Frame("10　1280 × 720（或 UI 150%）：單頁模式", 1280, 720, safe=43, legend=[
    "字級等比例換算（卡片標題 19／次要資料 16＝1920 的 28／24），不再縮小。左欄候選卡垂直捲動；格子維持 220 px，可拖曳。",
    "詳情固定在格子下方，不用覆層蓋住格子。題目與選題放在格子上方；按鍵與 1920 相同。"])
s = 2 / 3
x = 64
for i, n in enumerate(TOPS):
    on = n == "調查"
    f.R(x, 43, x + 100, 78, fill=TABON if on else TABOFF, outline=LINE, width=2 if on else 1)
    f.T(x + 50, 60, f"{i + 1} {n}", 18, "Bold" if on else "Regular", anchor="mm"); x += 106
x = 980
for n in ["時序軌", "人物板"]:
    on = n == "時序軌"
    f.R(x, 43, x + 110, 78, fill=TABON if on else TABOFF, outline=LINE, width=2 if on else 1)
    f.T(x + 55, 60, n, 18, "Bold" if on else "Regular", anchor="mm"); x += 118
f.T(64, 94, "候選卡", 22, "Bold")
for i in range(4):
    card2(f, 64, 128 + i * 128, 300, 116, f"短標題 {i + 1}", sel=i == 2, s=s)
f.R(372, 128, 380, 624, fill=(210, 204, 190)); f.R(372, 128, 380, 330, fill=(150, 145, 135))
f.T(420, 94, "題目：題目標題（○○室）", 20, "Bold")
f.R(1110, 88, 1216, 116, fill=TABON, outline=LINE); f.T(1163, 102, "選題 ▼", 17, anchor="mm")
for i, n in enumerate(["起因", "過程", "對照"]):
    xx = 420 + i * 266
    f.T(xx + 110, 140, n, 19, "Bold", anchor="mm")
    f.R(xx, 156, xx + 220, 376, outline=LINE, width=3); f.T(xx + 110, 266, "空格", 18, fill=(140, 140, 140), anchor="mm")
f.R(420, 396, 1216, 600, fill=CARD, outline=LINE, width=2)
photo(f, 432, 408, 632, 588, "", 1)
f.T(652, 412, "短標題 3", 22, "Bold"); f.T(652, 446, "來源房：○○室　可證明程度：直接", 16)
bars(f, 652, 480, [520, 460], h=12, gap=24)
f.R(652, 548, 792, 580, fill=TABON, outline=LINE); f.T(722, 564, "閱讀原文", 17, anchor="mm")
f.R(1096, 612, 1216, 644, fill=TABON, outline=LINE, width=2); f.T(1156, 628, "提交", 18, "Bold", anchor="mm")
f.T(420, 628, "方向鍵 移動　E 拿起　Esc 返回", 18, anchor="lm")
f.hdim(64, 364, 660, "300", BLUE); f.vdim(128, 244, 52, "116", BLUE)
f.hdim(420, 640, 386, "220"); f.vdim(156, 376, 1228, "220")
f.rulers([0, 64, 364, 420, 1216, 1280], [0, 43, 78, 128, 376, 600, 677, 720])
f.save("10_1280_single.png")
print("done")
