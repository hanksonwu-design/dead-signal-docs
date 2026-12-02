import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, "wire5.py"), encoding="utf-8").read().replace('print("done")', ""))
from PIL import Image, ImageDraw

def dim_all(f, box=(40, 128, 1880, 1040)):
    ov = Image.new("RGBA", f.im.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    od.rectangle([f.OX + box[0], f.OY + box[1], f.OX + box[2], f.OY + box[3]], fill=(30, 26, 20, 120))
    f.im = Image.alpha_composite(f.im.convert("RGBA"), ov).convert("RGB"); f.d = ImageDraw.Draw(f.im)

LOCKGREY = (160, 156, 146)

# ===== 03 選題（加未定位） =====
f = new1920("03　選題：切換正在進行的推理（含未定位）", [
    "從房間入口進入會直接帶入該題；平常按 B 停在上次的題目。只列已開啟的題目，不顯示總題數或完成率；已完成的到「5 紀錄」。",
    "清單最下方固定一列「未定位」（取得第一片後才出現）：跨幕碎片的唯讀頁，不能放卡、沒有提交（見 24）。"])
tabs5(f, "調查"); cand_grid(f, focus=0); puzzle_head(f); detail(f); slots(f, filled={0: 1}); submit(f)
dim_all(f)
f.R(1664, 136, 1824, 184, fill=TABON, outline=FOCUS, width=4); f.T(1744, 160, "選題 ▲", 26, anchor="mm")
f.R(1224, 192, 1824, 760, fill=CARD, outline=LINE, width=2)
items = [("題目標題（○○室）", "目前・已放 1 格"), ("題目標題（△△室）", "未開始"), ("題目標題（□□走廊）", "已放 2 格"), ("題目標題（××室）", "未開始")]
for i, (a, b) in enumerate(items):
    y = 208 + i * 104
    if i == 2: f.R(1232, y - 4, 1816, y + 92, outline=FOCUS, width=5)
    f.T(1252, y + 10, a, 28, "Bold"); f.T(1252, y + 52, b, 24, fill=(100, 100, 100))
    if i < 3: f.L([(1240, y + 96), (1808, y + 96)], fill=(210, 205, 195), width=1)
f.L([(1240, 636), (1808, 636)], fill=LINE, width=3)
f.T(1252, 652, "未定位", 28, "Bold"); f.T(1252, 694, "唯讀・跨幕碎片", 24, fill=(100, 100, 100))
f.P([(1776, 640), (1816, 640), (1816, 680)], fill=MID)
hint(f, "↑↓ 選題　E 切換　Esc 關閉")
f.hdim(1224, 1824, 772, "600"); f.vdim(208, 304, 1840, "104", BLUE)
f.rulers([0, 996, 1224, 1824, 1920], [0, 136, 192, 636, 760, 1080])
f.save("03_choose_puzzle.png")

# ===== 22 R25 時間帶疊合 =====
f = new1920("22　專用板範本③：時間帶疊合（R25）", [
    "焦點照「列」，↑↓ 選列；沒拿起時 ←／→ 照常移動焦點（最左再按 ← 越過書背回左頁）。按 E 拿起游標或一條帶，←／→ 才逐格移位，E 放下、Esc 放回原位。",
    "游標不預設位置、不吸附答案。拿起中分頁、翻頁暫停（同拿卡）。剖面板、簽名板同一條規則：板上會動的東西都先 E 拿起。",
    "下方讀數列出游標時刻三條帶的原值；十一秒用局部放大區。錯位提交只標出未對齊的缺格（圖中紅斜線＝提交後的樣子），不播歷史動作、不扣資源。",
    "排列草稿、已讀與放大位置都會保存。48 小時對帳是另一頁，不能當第四條帶。"])
tabs5(f, "調查"); cand_grid(f, focus=-1, titles={1: "門禁紀錄", 2: "電力紀錄", 3: "足跡／門端", 4: "短標題 4", 5: "短標題 5", 6: "短標題 6", 7: "短標題 7", 8: "短標題 8"})
board_head(f, "題目：七分鐘（○○室）", "專用板：時間帶疊合")
X0, X1 = 1110, 1824
f.T(996, 284, "時間尺", 22, "Bold", anchor="lm")
f.L([(X0, 296), (X1, 296)], fill=INK, width=2)
for k in range(15):
    x = X0 + k * 51; f.L([(x, 288), (x, 304)], fill=INK, width=2)
    if k % 2 == 0: f.T(x, 274, f"T{k}", 18, fill=GREY, anchor="mm")
bands = [("電力", [(1, 4), (7, 9)], 0), ("門禁", [(3, 5), (8, 10), (12, 13)], 1), ("足跡", [(6, 11)], 0)]
for i, (n, segs, off) in enumerate(bands):
    y = 324 + i * 100
    if i == 1:
        f.R(988, y - 8, 1832, y + 88, outline=FOCUS, width=5)
    f.T(996, y + 40, n, 26, "Bold", anchor="lm")
    if i == 1: f.T(996, y + 72, "已拿起", 18, "Bold", fill=BLUE, anchor="lm")
    f.R(X0, y, X1, y + 80, fill=CARD, outline=LINE, width=2)
    for a, b in segs:
        xa, xb = X0 + (a + off) * 51, X0 + (b + off) * 51
        f.R(xa, y + 16, min(xb, X1), y + 64, fill=(170, 165, 150), outline=LINE)
    if i == 1:
        f.R(X0 + 3, y + 3, X1 - 3, y + 77, outline=BLUE, width=4)
        for xx in range(X0 + 9 * 51, X0 + 10 * 51, 10): f.L([(xx, y + 4), (xx + 8, y + 76)], fill=RED, width=2)
        f.T(X0 + 9.5 * 51, y - 2, "缺格（提交後）", 18, "Bold", fill=RED, anchor="mb")
cx = X0 + 7 * 51
f.L([(cx, 290), (cx, 620)], fill=BLUE, width=4); f.P([(cx - 10, 306), (cx + 10, 306), (cx, 320)], fill=BLUE)
f.T(996, 652, "局部放大（十一秒）", 22, "Bold", fill=MID)
f.R(996, 680, 1824, 760, fill=CARD, outline=LINE, width=2)
for k in range(12): xx = 1016 + k * 66; f.L([(xx, 692), (xx, 748)], fill=(200, 196, 186), width=1); f.T(xx + 4, 700, f"{k}s", 16, fill=GREY)
f.R(1150, 726, 1480, 748, fill=(170, 165, 150))
f.T(996, 792, "游標 T7 的原值", 22, "Bold", fill=MID)
for i, (n, v) in enumerate([("電力", "旁路準備中"), ("門禁", "收到驗證・門未開"), ("足跡", "感測短峰")]):
    xx = 996 + i * 284
    f.R(xx, 820, xx + 260, 872, fill=CARD, outline=LINE); f.T(xx + 12, 846, f"{n}：{v}", 22, anchor="lm")
submit(f, 892, "提交排列")
f.T(996, 916, "提交後才標缺格", 22, fill=GREY, anchor="lm")
hint(f, "↑↓ 選列　E 拿起／放下　拿起中 ←→ 移位　Esc 放回")
f.vdim(324, 404, 984, "80")
f.rulers([0, 96, 924, 996, 1110, 1824, 1920], [0, 296, 324, 404, 620, 680, 760, 820, 872, 1016, 1080])
f.save("22_board_timeline.png")

# ===== 23 R27 別名鏈 =====
f = new1920("23　專用板範本④：別名鏈（R27）", [
    "三條鏈各三格：生活端 → 工作／帳號端 → 物流／展示端。展示終端的對照附件只在 R27 房內出現在候選卡，所以這題在現場開筆記本做。",
    "連好兩張卡後，要在兩端各選出相同的欄（校驗尾碼／入園日／轉運章；鏈 B 加登入雜湊、鏈 C 加移交編號）才鎖鏈；只連卡不選欄不算。",
    "錯配只回「眼前兩件仍不足以認定是同一人。」，不標欄、不清已鎖的鏈。三條都鎖後主動「合併到人物欄」；姓名只從已核實來源恢復，未知的留未知。"])
tabs5(f, "調查"); cand_grid(f, focus=-1, titles={1: "對照附件 1", 2: "對照附件 2", 3: "床位名單", 4: "工作名單", 5: "貨梯編號", 6: "展示卡", 7: "短標題 7", 8: "短標題 8"})
board_head(f, "題目：三條別名鏈（○○室）", "專用板：別名鏈")
cols = ["生活端", "工作／帳號端", "物流／展示端"]
for j, c in enumerate(cols): f.T(1076 + j * 250 + 105, 274, c, 22, "Bold", anchor="mm")
for i, ch in enumerate("ABC"):
    y = 296 + i * 112
    f.T(996, y + 46, f"鏈 {ch}", 24, "Bold", anchor="lm")
    for j in range(3):
        x = 1076 + j * 250
        filled = (i == 0) or (i == 1 and j < 3)
        if i == 1 and j == 2: f.R(x - 6, y - 6, x + 216, y + 98, outline=FOCUS, width=5)
        if filled:
            f.R(x, y, x + 210, y + 92, fill=CARD, outline=LINE, width=2); f.T(x + 12, y + 14, ["床位卡", "工號卡", "展示卡"][j], 22, "Bold"); f.T(x + 12, y + 52, "欄位…", 20, fill=MID)
        else:
            f.R(x, y, x + 210, y + 92, outline=LINE, width=2); f.T(x + 105, y + 46, "空格", 22, fill=(140, 140, 140), anchor="mm")
        if j < 2:
            col = INK if i == 0 else ((120, 170, 235) if (i == 1 and j == 1) else FAINT)
            f.L([(x + 212, y + 46), (x + 248, y + 46)], fill=col, width=5 if i < 2 else 2)
    if i == 0: f.T(996, y + 80, "已鎖", 20, "Bold", fill=BLUE, anchor="lm")
f.R(996, 640, 1824, 872, fill=CARD, outline=LINE, width=2)
f.T(1016, 652, "鏈 B：工作端 ↔ 物流端　兩端各選相同的欄", 24, "Bold")
opts = ["校驗尾碼", "入園日", "轉運章", "登入雜湊"]
for side, x in ((0, 1016), (1, 1424)):
    f.T(x, 696, "工號卡" if side == 0 else "展示卡", 22, fill=MID)
    for k, o in enumerate(opts):
        y = 730 + k * 34
        on = k in (0, 1) if side == 0 else k == 0
        f.R(x, y, x + 22, y + 22, outline=INK, width=2, fill=INK if on else CARD)
        f.T(x + 34, y + 11, o, 22, anchor="lm")
f.R(1416, 760, 1600, 794, outline=FOCUS, width=4)
submit(f, 892, "鎖鏈")
btn(f, 1300, 892, 1600, 940, "合併到人物欄", 24)
f.T(996, 916, "還有 2 條未鎖", 22, fill=GREY, anchor="lm")
hint(f, "方向鍵 移動　E 拿起／勾選　R 原文　Esc 返回")
f.rulers([0, 96, 924, 996, 1076, 1824, 1920], [0, 296, 408, 520, 640, 872, 1016, 1080])
f.save("23_board_alias.png")

# ===== 24 未定位（唯讀） =====
f = new1920("24　調查頁：未定位（唯讀）", [
    "從「選題」最下方進入。只顯示有來源支持的標題（例：未定位・同一夜？），不寫「主角」「逃跑」等歸屬；未取得的碎片不顯示。",
    "沒有格子、沒有提交；嘗試把卡拖進來會平滑彈回，不顯示「因果不成立」。R25 進房時展開，之後只留下仍未定位的碎片。"])
tabs5(f, "調查"); cand_grid(f, focus=-1)
f.T(996, 140, "題目：未定位（唯讀）", 30, "Bold")
f.R(1664, 136, 1824, 184, fill=TABON, outline=LINE, width=2); f.T(1744, 160, "選題 ▼", 26, anchor="mm")
f.R(996, 220, 1824, 600, fill=(242, 238, 228), outline=LINE, width=2)
f.T(1016, 236, "未定位 · 同一夜？", 30, "Bold")
for i in range(2):
    xx = 1016 + i * 400
    if i == 0: f.R(xx - 6, 290, xx + 386, 466, outline=FOCUS, width=5)
    f.R(xx, 296, xx + 380, 460, fill=CARD, outline=LINE, width=2)
    photo(f, xx + 12, 308, xx + 132, 448, "", 1)
    f.T(xx + 148, 312, f"碎片 {'AB'[i]}", 28, "Bold"); f.T(xx + 148, 356, "殘缺格式", 24, fill=MID); f.T(xx + 148, 392, "已核對格式", 24, fill=MID)
f.T(1016, 500, "標題依實際比對結果變化，不依持有數量升級", 22, fill=GREY)
f.T(996, 640, "碎片 A", 30, "Bold"); bars(f, 996, 690, [800, 700, 460])
btn(f, 996, 810, 1216, 858, "閱讀原文", 24)
hint(f, "方向鍵 移動　R 原文　Esc 返回")
f.rulers([0, 96, 924, 996, 1824, 1920], [0, 220, 296, 460, 600, 1016, 1080])
f.save("24_unlocated.png")

# ===== 25 空狀態 =====
f = new1920("25　調查頁：還沒有進行中的題目", [
    "第一題開啟前或全部完成時：左頁自動切到「全部」碎片庫（「本題」停用並寫原因），右頁只寫一句狀態，不列未開啟的題目、不提示去哪裡。",
    "焦點直接落在左頁第一張卡，仍可閱讀原文。"])
tabs5(f, "調查")
f.T(96, 140, "碎片庫", 36, "Bold")
f.R(260, 144, 344, 184, fill=(228, 224, 214), outline=FAINT); f.T(302, 164, "本題", 24, fill=LOCKGREY, anchor="mm")
chip(f, 353, 144, 84, "全部", True)
x = 556
for n in ["文件", "照片", "聲音", "物件"]: x = chip(f, x, 144, 84, n)
k = 0
for r in ROWS:
    for c in COLS:
        k += 1
        if k <= 5: card2(f, c, r, 405, 174, f"短標題 {k}", sel=k == 1)
pager(f, 96, 924, "第一幕　第 1 頁／1")
f.T(1410, 470, "目前沒有進行中的題目", 34, "Bold", fill=MID, anchor="mm")
f.T(1410, 530, "在房間裡湊齊可以整理的線索後，題目會出現在這裡。", 24, fill=GREY, anchor="mm")
hint(f, "方向鍵 移動　R 原文　Esc 返回")
f.rulers([0, 96, 924, 996, 1824, 1920], [0, 140, 204, 470, 1016, 1080])
f.save("25_empty.png")

# ===== 26 首次提示 =====
f = new1920("26　首次提示：只在前三幕出現", [
    "第一、二幕：必要碎片湊齊後，「3 調查」頁籤加細點，頁首出現一行紙條，看過即消失。第三幕：頁籤只閃一次，沒有紙條。第四幕起：完全不主動提示。",
    "紙條不寫答案、不指向未探索的房間；方向提示（OS）另依共用契約，預設 180 秒，可設 90／180／關閉。"])
tabs5(f, "觀察", dots=("調查",))
f.R(410, 58, 572, 126, outline=FOCUS, width=5)
f.R(96, 136, 924, 184, fill=(255, 250, 228), outline=LINE)
f.T(116, 160, "線索湊齊了，可以到「3 調查」整理。", 24, anchor="lm")
f.T(904, 160, "×", 26, fill=GREY, anchor="rm")
sts = ["● 已核對", "◐ 待核對", "○ 已讀摘記", "● 已核對", "◐ 待核對", "○ 已讀摘記", "◐ 待核對", "● 已核對"]
for i, st in enumerate(sts[:8]):
    y = 204 + i * 94
    f.R(96, y, 924, y + 86, fill=CARD, outline=LINE, width=2)
    photo(f, 106, y + 8, 176, y + 78, "", 1)
    f.T(196, y + 8, f"物件名稱 {i + 1}", 28, "Bold"); f.T(196, y + 48, "實讀來源：○○室・紙本", 24, fill=MID)
    btn(f, 744, y + 21, 912, y + 65, st, 24)
pager(f, 96, 924, "第 1 頁／2")
f.T(996, 160, "提示強度", 30, "Bold")
rows = [("第一、二幕", "頁籤細點＋一行紙條"), ("第三幕", "頁籤閃一次"), ("第四幕起", "不提示")]
for i, (a, b) in enumerate(rows):
    y = 220 + i * 72
    f.R(996, y, 1824, y + 60, fill=CARD, outline=LINE); f.T(1016, y + 30, a, 26, "Bold", anchor="lm"); f.T(1300, y + 30, b, 26, anchor="lm")
hint(f, "1–5 切分頁　Esc 返回")
f.rulers([0, 96, 416, 566, 924, 996, 1824, 1920], [0, 64, 136, 184, 1016, 1080])
f.save("26_first_hint.png")

# ===== 1280 共用 =====
def f1280(title, legend, active):
    f = Frame(title, 1280, 720, safe=43, legend=legend)
    x = 64
    for i, n in enumerate(TOPS):
        on = n == active
        f.R(x, 43, x + 100, 78, fill=TABON if on else TABOFF, outline=LINE, width=2 if on else 1)
        f.T(x + 50, 60, f"{i + 1} {n}", 18, "Bold" if on else "Regular", anchor="mm"); x += 106
    return f
S = 2 / 3
def sub1280(f, active):
    x = 980
    for n in ["時序軌", "人物板"]:
        on = n == active
        f.R(x, 43, x + 110, 78, fill=TABON if on else TABOFF, outline=LINE, width=2 if on else 1)
        f.T(x + 55, 60, n, 18, "Bold" if on else "Regular", anchor="mm"); x += 118

# 27 1280 觀察
f = f1280("27　1280 單頁：觀察", ["左欄清單垂直捲動（每列 300 × 58），右側固定顯示原件近景與摘記；字級同 1920 的 2／3（最小 16）。"], "觀察")
f.T(64, 94, "觀察", 22, "Bold")
sts = ["● 已核對", "◐ 待核對", "○ 已讀", "● 已核對", "◐ 待核對", "○ 已讀", "◐ 待核對", "● 已核對"]
for i, st in enumerate(sts):
    y = 128 + i * 62
    if i == 1: f.R(60, y - 4, 368, y + 62, outline=FOCUS, width=4)
    f.R(64, y, 364, y + 58, fill=CARD, outline=LINE)
    f.T(74, y + 6, f"物件名稱 {i + 1}", 19, "Bold"); f.T(74, y + 32, "○○室", 16, fill=MID); f.T(354, y + 30, st, 16, anchor="rm")
f.R(372, 128, 380, 624, fill=(210, 204, 190)); f.R(372, 128, 380, 330, fill=(150, 145, 135))
photo(f, 420, 94, 1216, 334, "原件近景", 18)
f.T(420, 348, "物件名稱 2", 22, "Bold"); f.T(1216, 352, "◐ 待核對", 18, "Bold", anchor="ra")
f.T(420, 384, "已讀摘記", 16, "Bold", fill=MID); bars(f, 420, 408, [760, 700], h=12, gap=22)
for i, n in enumerate(["本人請求", "實際處理"]):
    xx = 420 + i * 404
    f.R(xx, 470, xx + 392, 600, fill=CARD, outline=LINE); f.T(xx + 10, 478, n, 18, "Bold"); bars(f, xx + 10, 510, [340, 280], h=12, gap=24)
f.T(420, 628, "方向鍵 移動　R 原文　Esc 返回", 18, anchor="lm")
f.hdim(64, 364, 660, "300", BLUE)
f.rulers([0, 64, 364, 420, 1216, 1280], [0, 43, 94, 128, 334, 470, 600, 720])
f.save("27_1280_observation.png")

# 28 1280 路線
f = f1280("28　1280 單頁：路線", ["節點圖占左 700，右側 426 放詳情與快速返回；一次顯示 7 層，［ ］換樓段。圖例收進「？」按鈕。"], "路線")
f.T(64, 94, "路線　21F–27F", 22, "Bold")
for i in range(7):
    y = 128 + i * 70
    f.L([(100, y + 70), (760, y + 70)], fill=(214, 208, 194), width=1); f.T(66, y + 35, f"{27 - i}F", 16, fill=GREY, anchor="lm")
pos = {1: (220, 163, "梯間"), 2: (450, 163, "走廊 A"), 3: (650, 163, "儲物間"), 4: (450, 303, "機房"), 5: (220, 373, "宿舍"), 6: (220, 513, "梯間")}
for a, b in [(1, 2), (2, 3), (2, 4), (1, 5), (5, 6)]:
    f.L([pos[a][:2], pos[b][:2]], fill=INK, width=3)
for k, (x, y, n) in pos.items():
    if k == 3: f.R(x - 64, y - 24, x + 64, y + 24, outline=FOCUS, width=4)
    if k == 2: f.R(x - 58, y - 18, x + 58, y + 18, fill=INK); f.T(x, y, n, 18, "Bold", fill=(255, 255, 255), anchor="mm")
    else: f.R(x - 58, y - 18, x + 58, y + 18, fill=CARD, outline=LINE); f.T(x, y, n, 18, anchor="mm")
f.R(790, 94, 1216, 600, fill=CARD, outline=LINE)
f.T(806, 106, "儲物間", 22, "Bold"); f.T(806, 140, "27F・安全中繼", 16, fill=GREY)
photo(f, 806, 170, 1200, 330, "", 1)
f.T(806, 346, "～ 有未解訊號", 18); f.T(806, 372, "◤ 有新殘留訊號", 18)
for i, (a, b) in enumerate([("西側門 → 走廊 A", "連通"), ("貨梯", "結構中斷")]):
    y = 410 + i * 40; f.T(806, y, a, 16); f.T(1200, y, b, 16, fill=MID, anchor="ra")
btn(f, 806, 510, 1046, 550, "快速返回到這裡", 18, True)
btn(f, 1160, 510, 1200, 550, "？", 18)
f.T(64, 628, "方向鍵 沿通路　E 快速返回　［ ］ 換樓段　Esc 返回", 18, anchor="lm")
f.hdim(64, 760, 660, "700", BLUE); f.hdim(790, 1216, 620, "426", BLUE)
f.rulers([0, 64, 760, 1216, 1280], [0, 43, 94, 128, 600, 720])
f.save("28_1280_route.png")

# 29 1280 結論
f = f1280("29　1280 單頁：結論選擇", ["三格放滿後，格子縮成 140 高，上方換成三個說法（各 44 高）；焦點回左欄時說法收成一行、改顯示詳情（同 06b）。"], "調查"); sub1280(f, "時序軌")
f.T(64, 94, "候選卡", 22, "Bold")
for i in range(4): card2(f, 64, 128 + i * 128, 300, 116, f"短標題 {i + 1}", s=S)
f.R(372, 128, 380, 624, fill=(210, 204, 190)); f.R(372, 128, 380, 330, fill=(150, 145, 135))
f.T(420, 94, "題目：題目標題（○○室）", 20, "Bold")
f.R(1110, 88, 1216, 116, fill=TABON, outline=LINE); f.T(1163, 102, "選題 ▼", 17, anchor="mm")
f.T(420, 132, "這三張卡說明了什麼？", 20, "Bold")
for i in range(3):
    y = 164 + i * 52; sel = i == 1
    f.R(420, y, 1216, y + 44, fill=TABON if sel else CARD, outline=FOCUS if sel else LINE, width=4 if sel else 1)
    f.E(434, y + 13, 452, y + 31, outline=INK, width=2, fill=INK if sel else CARD)
    f.T(466, y + 22, f"說法{'一二三'[i]}：一句完整的推論（≤ 30 字）", 19, anchor="lm")
f.T(420, 336, "選中卡片：短標題 1", 16, "Bold", fill=MID); btn(f, 600, 326, 720, 352, "閱讀原文", 16)
for i, n in enumerate(["起因", "過程", "對照"]):
    xx = 420 + i * 266
    f.T(xx + 110, 378, n, 19, "Bold", anchor="mm")
    f.R(xx, 394, xx + 220, 534, fill=CARD, outline=LINE, width=2); photo(f, xx + 8, 402, xx + 212, 494, "", 1); f.T(xx + 10, 500, f"短標題 {i + 1}", 18, "Bold")
f.R(1096, 560, 1216, 592, fill=TABON, outline=LINE, width=2); f.T(1156, 576, "提交", 18, "Bold", anchor="mm")
f.T(420, 576, "已放 3／3 格", 16, fill=GREY, anchor="lm")
f.T(420, 628, "↑↓ 選說法　E 確認　R 原文　Esc 返回", 18, anchor="lm")
f.vdim(394, 534, 1228, "140"); f.vdim(164, 208, 408, "44", BLUE)
f.rulers([0, 64, 364, 420, 1216, 1280], [0, 43, 128, 164, 320, 394, 534, 720])
f.save("29_1280_conclusion.png")

# 30 1280 人物板
f = f1280("30　1280 單頁：人物板", ["關係圖 796 × 220（最多 6 個頭像，2 列 × 3），下方欄位 796 × 230；拿起卡片時同 05b 只在可放的頭像間循環。"], "調查"); sub1280(f, "人物板")
f.T(64, 94, "候選卡", 22, "Bold")
for i in range(4): card2(f, 64, 128 + i * 128, 300, 116, f"短標題 {i + 1}", s=S, sel=i == 1)
f.R(372, 128, 380, 624, fill=(210, 204, 190)); f.R(372, 128, 380, 330, fill=(150, 145, 135))
f.T(420, 94, "題目：題目標題（○○室）", 20, "Bold")
f.R(1110, 88, 1216, 116, fill=TABON, outline=LINE); f.T(1163, 102, "選題 ▼", 17, anchor="mm")
nd = {"A": (520, 180), "B": (800, 180), "C": (1080, 180), "D": (660, 290), "?": (940, 290)}
for a, b in [("A", "B"), ("B", "C"), ("A", "D"), ("B", "?")]: f.L([nd[a], nd[b]], fill=INK, width=2)
for k, (x, y) in nd.items():
    f.R(x - 40, y - 46, x + 40, y + 46, fill=CARD, outline=LINE)
    if k == "?": f.T(x, y - 6, "?", 36, "Bold", fill=GREY, anchor="mm")
    else: photo(f, x - 32, y - 40, x + 32, y + 18, "", 1)
    f.T(x, y + 32, k if k == "?" else f"人物 {k}", 16, "Bold", anchor="mm")
f.R(420, 360, 1216, 590, fill=CARD, outline=LINE)
f.T(434, 370, "人物 D", 22, "Bold")
for i, (n, v) in enumerate([("欄位一", "已填入的內容"), ("欄位二", "被證據改寫後的內容"), ("欄位三", "空欄")]):
    y = 414 + i * 50; f.T(434, y, n, 18, "Bold", fill=MID); f.T(530, y, v, 19, fill=GREY if v == "空欄" else INK)
f.R(1076, 600, 1216, 632, fill=TABON, outline=LINE, width=2); f.T(1146, 616, "提交人物板", 16, "Bold", anchor="mm")
f.T(420, 616, "方向鍵 移動　E 拿起　R 原文　Esc 返回", 18, anchor="lm")
f.vdim(128, 344, 1228, "220"); f.vdim(360, 590, 1228, "230")
f.rulers([0, 64, 364, 420, 1216, 1280], [0, 43, 128, 344, 360, 590, 720])
f.save("30_1280_people.png")

# ===== 31 按鍵總表 =====
f = Frame("31　筆記本按鍵總表（粗體＝新定）", legend=[
    "粗體＝新定：筆記本內右鍵＝返回；十字鍵只移動焦點；M／F／B 跳到對應分頁；子頁改 View；板上會動的東西先 E 拿起。",
    "R3 不在筆記本裡用，只留給凝固瞬間的「重設視角」；L3 只是捷徑，「本題／全部」也能用方向鍵移過去按 A。",
    "所有動作都可改鍵；拿著卡片或板上物件時，分頁、翻頁、子頁切換暫停。Esc／B 一層層退，退出筆記本後再按一次才是暫停（見 32）。"])
rows = [("動作", "鍵盤／滑鼠", "手把", True),
        ("移動焦點", "方向鍵／WASD", "左搖桿／十字鍵", False), ("確認・拿起・放下", "E／Enter／左鍵", "A", False),
        ("返回・取消", "Esc／右鍵", "B", False), ("關閉筆記本", "Tab", "Y", False),
        ("切分頁", "1–5", "LB／RB", False), ("翻頁・換樓段", "［ ］／滾輪", "LT／RT", False),
        ("直接開原文", "R", "X", False), ("本題／全部", "Z", "L3（可不用）", False), ("切子頁", "C", "View", False),
        ("跳到路線頁", "M", "—", False), ("跳到照片（觀察）", "F", "—", False), ("跳到調查頁", "B", "—（用 LB／RB）", False),
        ("終軌放下", "按住 E 2 秒", "按住 A 2 秒", False), ("板上拿起・放下", "E", "A", False)]
new = {"返回・取消", "跳到路線頁", "跳到照片（觀察）", "跳到調查頁", "移動焦點", "切子頁", "本題／全部", "板上拿起・放下"}
for i, (a, b, c, head) in enumerate(rows):
    y = 80 + i * 60
    f.R(96, y, 1824, y + 56, fill=TABON if head else CARD, outline=LINE)
    w = "Bold" if head or a in new else "Regular"
    f.T(120, y + 28, a, 26, w, anchor="lm"); f.T(760, y + 28, b, 26, w, anchor="lm"); f.T(1340, y + 28, c, 26, w, anchor="lm")
f.save("31_keymap.png")

# ===== 32 各模式與筆記本、Esc =====
f = Frame("32　各模式能不能開筆記本、Esc 會走到哪", legend=[
    "依 07-03 §2.3：調查板已併進筆記本的「3 調查」分頁，所以「可開調查板」＝開筆記本並直接落在調查分頁。",
    "按了開不了時一定給回應：底部一行灰字說明原因（例如「潛行中不能翻筆記本」）＋短音效，不靜默吞鍵。",
    "Esc 一層層退：拿起中→放回；子層（原文、選題）→回上一層；筆記本頂層→關閉回遊戲；遊戲中再按→暫停選單（存檔、設定）。"])
rows = [("模式", "Tab／Y（筆記本）", "B（調查分頁）", "Esc／B 鈕", True),
        ("WORLD 探索", "開", "開", "暫停選單", False),
        ("NOTEBOOK 筆記本", "關閉", "跳到調查分頁", "回上一層；頂層＝關閉", False),
        ("DOCUMENT 文件", "不行（灰字）", "不行（灰字）", "關文件", False),
        ("TERMINAL 終端", "不行（灰字）", "不行（灰字）", "關終端／取消未提交", False),
        ("FROZEN 凝固", "只開證據快捷", "開（凝固保持）", "先關上層，再退出凝固", False),
        ("SIGNAL_GAMBIT", "只開設備抽屜", "不行（灰字）", "先收抽屜，再按＝暫停", False),
        ("STEALTH 潛行", "不行（灰字）", "不行（灰字）", "暫停選單", False),
        ("FINALE_ACTION", "依橋段", "依橋段", "commit 前取消 setup", False),
        ("PAUSE 暫停", "不行", "不行", "返回遊戲", False)]
cols = [120, 600, 1020, 1420]
for i, r in enumerate(rows):
    y = 80 + i * 76; head = r[4]
    f.R(96, y, 1824, y + 70, fill=TABON if head else CARD, outline=LINE)
    for j in range(4):
        t = r[j]; col = GREY if "不行" in t else INK
        f.T(cols[j], y + 35, t, 26, "Bold" if head or j == 0 else "Regular", fill=INK if head else col, anchor="lm")
f.R(96, 880, 1824, 1000, fill=(255, 255, 255), outline=BLUE, width=2)
f.T(120, 912, "灰字回應範本（底部提示列位置，2 秒淡出）", 24, "Bold", fill=BLUE, anchor="lm")
f.T(120, 962, "潛行中不能翻筆記本　／　終端開著時不能翻筆記本　／　先把設備抽屜收起來", 26, fill=GREY, anchor="lm")
f.save("32_mode_rules.png")
print("done")
