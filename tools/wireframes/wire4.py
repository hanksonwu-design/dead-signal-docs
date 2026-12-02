import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "wire3.py"), encoding="utf-8").read()
src = src.replace('print("done")', "")

def rep(a, b, count=None):
    global src
    assert a in src, a
    src = src.replace(a, b)

# 4. 直接開原文：所有卡片焦點頁的提示
rep("方向鍵 移動　E 拿起　Esc 返回", "方向鍵 移動　E 拿起　R 原文　Esc 返回")
# 5. 手把／鍵盤捷徑標在元件旁
rep('    chip(f, x, 144, 84, "全部", mode == "全部")\n',
    '    chip(f, x, 144, 84, "全部", mode == "全部")\n    keycap(f, 444, 164, "Z／L3")\n')
rep('f.T(x + 75, 222, n, 26, "Bold" if on else "Regular", anchor="mm"); x += 160\n',
    'f.T(x + 75, 222, n, 26, "Bold" if on else "Regular", anchor="mm"); x += 160\n    keycap(f, 1320, 222, "C／View")\n')
rep('405 × 174）。"])',
    '405 × 174）。",\n    "快捷（焦點不用移過去）：R／X＝閱讀原文　Z／L3＝本題／全部　C／View＝時序軌／人物板。這三組鍵目前在筆記本裡都沒有其他用途。"])')
# 1. 06 結論頁：焦點在右頁的狀態
rep("三格都有卡後，右頁上半由詳情換成三個說法；下方保留一行選中卡片，可隨時「閱讀原文」回查。說法順序固定，不標正解。",
    "焦點在右頁：上半是三個說法，下方一行選中卡片可「閱讀原文」；焦點移回左頁看卡時，說法收成一行、改顯示詳情（見 06b）。")
rep('hint(f, "↑↓ 選說法　E 確認　Esc 返回")', 'hint(f, "↑↓ 選說法　E 確認　R 原文　Esc 返回")')

head = src.split("for fn in os.listdir(OUT)")[0]
body = "for fn in os.listdir(OUT)" + src.split("for fn in os.listdir(OUT)")[1]

def keycap(f, x, cy, t):
    w = f.tw(t, 20, "Bold")
    f.R(x, cy - 16, x + w + 16, cy + 16, fill=(255, 255, 255), outline=BLUE, width=2)
    f.T(x + 8 + w / 2, cy, t, 20, "Bold", fill=BLUE, anchor="mm")

exec(head)
exec(body)

def dash(f, x0, y0, x1, y1, col=LINE, w=3, step=18):
    for x in range(int(x0), int(x1), step):
        f.L([(x, y0), (min(x + step / 2, x1), y0)], fill=col, width=w); f.L([(x, y1), (min(x + step / 2, x1), y1)], fill=col, width=w)
    for y in range(int(y0), int(y1), step):
        f.L([(x0, y), (x0, min(y + step / 2, y1))], fill=col, width=w); f.L([(x1, y), (x1, min(y + step / 2, y1))], fill=col, width=w)

def arrow(f, x0, y0, x1, y1, col=BLUE, w=5):
    f.L([(x0, y0), (x1, y1)], fill=col, width=w)
    d = 1 if x1 > x0 else -1
    f.P([(x1, y1), (x1 - 18 * d, y1 - 12), (x1 - 18 * d, y1 + 12)], fill=col)

def badge(f, cx, cy, t, col=BLUE):
    f.E(cx - 17, cy - 17, cx + 17, cy + 17, fill=col); f.T(cx, cy, t, 20, "Bold", fill=(255, 255, 255), anchor="mm")

# ===== 02b 換卡與放回卡池 =====
f = new1920("02b　調查頁：拿起格內的卡（互換／放回卡池）", [
    "拿起格內的卡後，可放目標＝三個格子＋「放回卡池」，←／→ 依序循環（淡藍框＝可放）；Esc 取消＝卡回到原格。",
    "放到已有卡的格子＝互換：被換下的卡回到你拿起的位置（從卡池拿的回卡池，從另一格拿的回那一格）。",
    "放回卡池後焦點留在空出來的格子，方便直接補下一張。滑鼠：把卡拖回左頁任何位置＝放回卡池。"])
tabs5(f, "調查"); cand_grid(f, focus=0); puzzle_head(f); detail(f, title="短標題 2")
slots(f, filled={0: 1, 2: 4}, hi=0, avail=True)
f.R(1274, 566, 1546, 838, outline=(120, 170, 235), width=4)
f.R(1280, 572, 1540, 832, fill=PAPER); dash(f, 1280, 572, 1540, 832)
f.T(1410, 702, "（原位置）", 24, fill=(140, 140, 140), anchor="mm")
fx, fy = 1006, 700
f.R(fx + 8, fy + 8, fx + 268, fy + 121, fill=SHADOW); card2(f, fx, fy, 260, 113, "短標題 2", s=0.65)
f.R(996, 852, 1236, 900, fill=TABON, outline=(120, 170, 235), width=4); f.T(1116, 876, "放回卡池", 26, "Bold", anchor="mm")
submit(f)
f.T(996, 930, "落點有卡：E＝互換，短標題 1 回到「過程」格", 24, "Bold", fill=FOCUS, anchor="lm")
hint(f, "←→ 選格／放回卡池　E 放下　Esc 取消")
f.hdim(996, 1236, 842, "240", BLUE)
f.rulers([0, 96, 924, 996, 1236, 1824, 1920], [0, 204, 572, 832, 852, 900, 1016, 1080])
f.save("02b_swap_return.png")

# ===== 05b 人物板：拿起中 =====
f = new1920("05b　人物板：拿起卡片之後", [
    "拿起後關係圖只留「這張卡能放的對象」可選，其餘變淡；←／→ 依閱讀順序（左→右、上→下）在 ①②③ 間循環，不必猜方向。",
    "放到頭像後，焦點進入該人物的欄位，↑／↓ 選欄位、E 寫入；Esc 退回上一步。放下不判定，整張按「提交人物板」才判定。",
    "每題頭像上限 6 個（2 列 × 3，關係圖 310 高放得下）；超過就拆成兩題，不做縮放或捲動。"])
tabs5(f, "調查"); cand_grid(f, focus=0, ghost=3); puzzle_head(f, "人物板")
nodes = {"A": (1100, 336), "B": (1400, 326), "C": (1700, 336), "D": (1250, 486), "E": (1580, 492)}
targets = {"A": "1", "D": "2", "E": "3"}
FAINT = (190, 186, 176)
def ln2(a, b, kind):
    (x0, y0), (x1, y1) = nodes[a], nodes[b]
    col = FAINT
    if kind == "double": f.L([(x0, y0 - 4), (x1, y1 - 4)], fill=col, width=2); f.L([(x0, y0 + 4), (x1, y1 + 4)], fill=col, width=2)
    elif kind == "dot":
        for k in range(0, 18, 2): f.L([(x0 + (x1 - x0) * k / 18, y0 + (y1 - y0) * k / 18), (x0 + (x1 - x0) * (k + 1) / 18, y0 + (y1 - y0) * (k + 1) / 18)], fill=col, width=3)
    else: f.L([(x0, y0), (x1, y1)], fill=col, width=3)
ln2("A", "B", "solid"); ln2("B", "C", "double"); ln2("A", "D", "dot"); ln2("B", "E", "solid")
for k, (x, y) in nodes.items():
    on = k in targets
    if on: f.R(x - 62, y - 72, x + 62, y + 76, outline=(120, 170, 235), width=4)
    if k == "D": f.R(x - 68, y - 78, x + 68, y + 82, outline=FOCUS, width=6)
    f.R(x - 56, y - 66, x + 56, y + 70, fill=CARD if on else PAPER, outline=LINE if on else FAINT, width=2)
    if k == "E": f.T(x, y - 8, "?", 56, "Bold", fill=(120, 120, 120), anchor="mm")
    else: photo(f, x - 46, y - 56, x + 46, y + 26, "", 1) if on else f.R(x - 46, y - 56, x + 46, y + 26, fill=(220, 216, 206))
    f.T(x, y + 48, "?" if k == "E" else f"人物 {k}", 24, "Bold", fill=INK if on else (170, 166, 156), anchor="mm")
    if on: badge(f, x - 56, y - 66, targets[k])
fx, fy = 1300, 466
f.R(fx + 6, fy + 6, fx + 216, fy + 102, fill=SHADOW); card2(f, fx, fy, 210, 96, "短標題 3", s=0.55)
f.R(996, 584, 1824, 904, fill=CARD, outline=LINE, width=2)
f.T(1016, 596, "人物 D", 34, "Bold"); f.T(1804, 612, "放到頭像後在這裡選欄位", 24, fill=(110, 110, 110), anchor="ra")
for i, (n, v) in enumerate([("欄位一", "已填入的內容（來源卡）"), ("欄位二", "被證據改寫後的內容"), ("欄位三", "")]):
    y = 668 + i * 72
    f.T(1016, y, n, 26, "Bold", fill=(90, 90, 90))
    if v: f.T(1160, y, v, 28)
    else:
        for xx in range(1160, 1780, 20): f.L([(xx, y + 34), (xx + 10, y + 34)], fill=LINE, width=2)
        f.T(1170, y, "空欄", 24, fill=(140, 140, 140))
f.T(996, 940, "拿起：短標題 3", 24, "Bold", fill=FOCUS, anchor="lm")
submit(f, 916, "提交人物板")
hint(f, "←→ 換對象　E 放下　Esc 取消")
f.vdim(260, 570, 984, "關係圖 310")
f.rulers([0, 96, 924, 996, 1824, 1920], [0, 204, 260, 570, 584, 904, 1016, 1080])
f.save("05b_people_holding.png")

# ===== 06b 結論：焦點回左頁 =====
f = new1920("06b　時序軌結論：焦點在左頁看卡時", [
    "焦點在左頁卡片：右頁上半改回顯示這張卡的詳情，三個說法收成一行（保留已選的說法）。",
    "越過書背回右頁時說法區展開，停在上次選的說法。換掉任何一格的卡，已選說法會清掉，避免說法對不上新排法。"])
tabs5(f, "調查"); cand_grid(f, focus=4); puzzle_head(f); detail(f, title="短標題 4")
f.R(996, 520, 1824, 572, fill=CARD, outline=LINE, width=2)
f.T(1016, 546, "說法：● 說法二（已選）", 26, "Bold", anchor="lm")
f.T(1804, 546, "→ 回右頁展開", 24, fill=(110, 110, 110), anchor="rm")
slots(f, y=640, h=200, filled={0: 1, 1: 2, 2: 3})
submit(f, 860)
hint(f, "方向鍵 移動　E 拿起　R 原文　Esc 返回")
f.vdim(520, 572, 984, "52"); f.vdim(260, 500, 984, "240")
f.rulers([0, 96, 924, 996, 1824, 1920], [0, 260, 500, 520, 572, 640, 840, 1016, 1080])
f.save("06b_conclusion_left.png")

# ===== 11 焦點順序 =====
f = new1920("11　焦點順序：列、越過書背、回來的位置", [
    "照「列」移動：同一列內 ←／→，列與列之間 ↑／↓；藍色編號＝列順序。列的最右（最左）一個再按 →（←）才越過書背。",
    "A　越過書背進右頁：回到右頁上次的焦點；第一次進來停在第一個空格。　B　回左頁：回到上次那張卡。",
    "06 說法狀態時，第 3 列換成三個說法（各一列）＋選中卡片列；人物板時第 3、4 列換成關係圖（拿起時見 05b）。"])
tabs5(f, "調查"); cand_grid(f, focus=0); puzzle_head(f); detail(f)
slots(f, filled={0: 1}, hi=1); submit(f)
hint(f, "方向鍵 移動　E 拿起　R 原文　Esc 返回")
for i, y in enumerate([164, 291, 481, 671, 861, 988]): badge(f, 64, y, f"L{i + 1}" if i else "L1")
for i, y in enumerate([160, 222, 477, 702, 876]): badge(f, 1856, y, f"R{i + 1}")
f.T(1150, 160, "", 1)
arrow(f, 880, 600, 1040, 600); f.R(880, 560, 920, 590, fill=(255, 255, 255)); f.T(900, 575, "A", 24, "Bold", fill=BLUE, anchor="mm")
arrow(f, 1040, 650, 880, 650); f.R(880, 660, 920, 690, fill=(255, 255, 255)); f.T(900, 675, "B", 24, "Bold", fill=BLUE, anchor="mm")
f.rulers([0, 64, 96, 924, 996, 1824, 1920], [0, 164, 291, 481, 671, 861, 988, 1080])
f.save("11_focus_order.png")
print("done")
