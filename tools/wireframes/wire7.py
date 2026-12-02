import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, "wire2.py"), encoding="utf-8").read())
GREY = (110, 110, 110); MID = (90, 90, 90)
SCENE = (52, 56, 60); SC2 = (72, 76, 80); SC3 = (92, 96, 100); WH = (236, 236, 230); WG = (170, 172, 170)
TPANEL = (16, 25, 35); TLINE = (90, 110, 125); TTXT = (200, 214, 222); TDIM = (110, 128, 140)
for k in [p for p in os.listdir(OUT) if p[:2].isdigit() and int(p[:2]) >= 33]: os.remove(os.path.join(OUT, k))

def keycap(f, x, cy, t, dark=False):
    w = f.tw(t, 20, "Bold")
    f.R(x, cy - 16, x + w + 16, cy + 16, fill=(30, 30, 30) if dark else (255, 255, 255), outline=WH if dark else BLUE, width=2)
    f.T(x + 8 + w / 2, cy, t, 20, "Bold", fill=WH if dark else BLUE, anchor="mm")
    return x + w + 24

def scene(f, dim=1.0, label="場景（實景）"):
    c = lambda col: tuple(int(v * dim) for v in col)
    f.R(0, 0, 1919, 1079, fill=c(SCENE))
    f.P([(0, 760), (1920, 760), (1920, 1080), (0, 1080)], fill=c(SC2))
    f.R(240, 300, 560, 760, fill=c(SC3), outline=c((40, 40, 40)), width=3)          # 門
    f.R(1320, 360, 1720, 700, fill=c(SC2), outline=c((40, 40, 40)), width=3)        # 櫃
    for y in (440, 520, 600): f.L([(1320, y), (1720, y)], fill=c((40, 40, 40)), width=3)
    f.R(820, 560, 1100, 760, fill=c(SC3), outline=c((40, 40, 40)), width=3)         # 桌
    f.T(1900, 1060, label, 20, fill=c(WG), anchor="rb")

def hold_bar(f, x, y, w, text, p=0.45, dark=True, h=44):
    f.R(x, y, x + w, y + h, fill=(20, 20, 20) if dark else CARD, outline=WH if dark else LINE, width=2)
    f.R(x + 3, y + 3, x + 3 + (w - 6) * p, y + h - 3, fill=(120, 120, 110) if dark else (200, 196, 186))
    f.T(x + 16, y + h / 2, text, 24, "Bold", fill=WH if dark else INK, anchor="lm")

def stab(f, v=None, note=None):
    f.T(1856, 96, "（右上留空）", 20, fill=(110, 110, 110), anchor="rm")

def sub(f, src, line, y=890):
    w = max(f.tw(src + "　" + line, 30), 400)
    f.R(960 - w / 2 - 24, y - 30, 960 + w / 2 + 24, y + 30, fill=(0, 0, 0))
    f.T(960, y, src + "　" + line, 30, fill=WH, anchor="mm")

def hintbar(f, items, y=990, dark=True):
    x = 96
    for k, t in items:
        x = keycap(f, x, y, k, dark); f.T(x - 4, y, t, 22, fill=WH if dark else INK, anchor="lm"); x += f.tw(t, 22) + 24

# ===== 33 HUD 探索 =====
f = Frame("33　探索 HUD（WORLD）", legend=[
    "四角各放一件事：左上＝實景／感知／凝固（切換後 1.2 秒，可設常駐）；上中＝自動存檔圖示；右上＝留空（體力不顯示數字）；下中＝字幕。",
    "互動提示只在焦點熱點旁出現「動詞＋按鍵」，不描整個物件、不揭露答案。教學提示同操作成功 3 次後淡出，90 秒沒操作或改鍵後再顯示。",
    "HUD 不顯示：恐慌條、生命值、任務清單、敵人血量、收集率、怨靈位置、道德值。一般 Toast 放左下 4 秒並寫入訊息紀錄。"])
scene(f)
f.T(96, 96, "實景", 28, "Bold", fill=WH, anchor="lm"); f.T(176, 96, "（1.2 秒後淡出）", 20, fill=WG, anchor="lm")
f.E(944, 80, 976, 112, outline=WH, width=3); f.T(960, 136, "自動存檔（無聲・≥0.8 秒）", 18, fill=WG, anchor="mm")
stab(f)
# 熱點
f.E(952, 632, 968, 648, fill=WH); f.R(900, 590, 1020, 690, outline=WH, width=2)
f.R(1040, 612, 1250, 668, fill=(0, 0, 0)); x = keycap(f, 1052, 640, "E", True); f.T(x, 640, "查看抽屜", 26, fill=WH, anchor="lm")
f.T(1040, 690, "焦點熱點：小圓點＋單框", 18, fill=WG)
# 出口
f.P([(380, 520), (420, 560), (380, 600)], outline=WH, width=3); f.T(436, 560, "出口", 22, fill=WH, anchor="lm")
# toast
f.R(96, 760, 620, 816, fill=(0, 0, 0)); f.T(116, 788, "[證據] 已保存：接收名冊。", 24, fill=WH, anchor="lm")
f.T(96, 830, "Toast（4 秒）", 18, fill=WG)
sub(f, "[門外／左側]", "拖行聲停止。")
hintbar(f, [("Tab／Y", "筆記本"), ("B／View", "調查"), ("M／十字上", "路線"), ("F／十字下", "照片"), ("Q／LT", "感應"), ("Esc／Start", "暫停")])
f.hdim(64, 1856, 50, "安全區 64")
f.rulers([0, 64, 960, 1856, 1920], [0, 64, 96, 640, 788, 890, 990, 1080])
f.save("33_hud_world.png")

# ===== 34 HUD 狀態元件 =====
f = Frame("34　HUD 狀態元件：熱點形狀、長按簽核列、疲累與存檔失敗", legend=[
    "熱點形狀照 07-03 §4.3：形狀＋文字，不只靠顏色。不可用的原因只在玩家主動選取後才出現。",
    "長按不是充能圓環，而是逐字填滿的「處理／簽核列」；放開立即回復，完成才寫入結果。設定可全域改成「按一下開始、再按一下確認」。",
    "體力不顯示數字，只用外圈柔焦、喘息與放慢移動；歸零時停下喘息約 2 秒，必要查看與門禁照常可用。存檔失敗不淡出，持續顯示到下一次寫入成功。"])
scene(f, 0.8)
items = [("查看", "小圓點＋單框"), ("出口", "開口箭頭"), ("強殘留", "雙圓環＋波形"), ("需長按", "水平簽核列"), ("不可用", "斜線框＋原因")]
for i, (n, d) in enumerate(items):
    x = 140 + i * 340; y = 260
    f.R(x, y, x + 300, y + 260, fill=(0, 0, 0), outline=WG)
    cx, cy = x + 150, y + 100
    if n == "查看": f.E(cx - 8, cy - 8, cx + 8, cy + 8, fill=WH); f.R(cx - 50, cy - 40, cx + 50, cy + 40, outline=WH, width=2)
    if n == "出口": f.P([(cx - 20, cy - 36), (cx + 24, cy), (cx - 20, cy + 36)], outline=WH, width=4)
    if n == "強殘留":
        f.E(cx - 40, cy - 40, cx + 40, cy + 40, outline=WH, width=3); f.E(cx - 24, cy - 24, cx + 24, cy + 24, outline=WH, width=3)
        f.L([(cx - 60, cy + 60), (cx - 40, cy + 48), (cx - 20, cy + 70), (cx, cy + 50), (cx + 20, cy + 66), (cx + 40, cy + 52), (cx + 60, cy + 60)], fill=WH, width=2)
    if n == "需長按": hold_bar(f, x + 20, cy - 22, 260, "凝神查看", 0.55)
    if n == "不可用":
        f.R(cx - 50, cy - 40, cx + 50, cy + 40, outline=WG, width=2); f.L([(cx - 50, cy + 40), (cx + 50, cy - 40)], fill=WG, width=2)
    f.T(cx, y + 190, n, 28, "Bold", fill=WH, anchor="mm"); f.T(cx, y + 230, d, 20, fill=WG, anchor="mm")
f.T(140 + 4 * 340 + 150, 420, "門禁未供電", 18, fill=WH, anchor="mm")
# 疲累
f.R(140, 640, 900, 860, fill=(0, 0, 0), outline=WG)
for k in range(3): f.R(148 + k * 6, 648 + k * 6, 892 - k * 6, 852 - k * 6, outline=(60 + k * 14,) * 3, width=2)
f.T(190, 690, "疲累：沒有數字或條", 24, "Bold", fill=WH)
f.T(190, 740, "外圈微糊＋喘息聲＋移動變慢（四階）", 24, fill=WH)
f.T(190, 790, "歸零：停下喘息約 2 秒，不鎖必要操作", 22, fill=WG)
f.R(980, 640, 1780, 860, fill=(0, 0, 0), outline=WG)
f.T(1010, 680, "上中：存檔失敗（持續）", 24, "Bold", fill=WH)
f.R(1010, 730, 1750, 790, fill=(60, 20, 20), outline=WH); f.T(1030, 760, "保存失敗；目前進度尚未寫入　［重試］", 26, fill=WH, anchor="lm")
f.T(1010, 826, "焦點不會自動跳去［重試］；暫停選單裡也有同一個入口", 20, fill=WG)
f.rulers([0, 140, 440, 1780, 1920], [0, 260, 520, 640, 860, 1080])
f.save("34_hud_states.png")

# ===== 35 TERMINAL 一般查閱 =====
def term_frame(f, title, dev=("供電 正常", "媒介 已插入", "憑證 一般")):
    scene(f, 0.45)
    f.R(160, 100, 1760, 960, fill=TPANEL, outline=TLINE, width=2)
    f.T(200, 150, title, 30, "Bold", fill=TTXT, anchor="lm")
    x = 1720
    for t in reversed(dev):
        w = f.tw(t, 22); f.R(x - w - 24, 130, x, 170, outline=TLINE); f.T(x - 12, 150, t, 22, fill=TTXT, anchor="rm"); x -= w + 36
    f.L([(160, 196), (1760, 196)], fill=TLINE, width=1)

f = Frame("35　現場終端：一般查閱（TERMINAL）", legend=[
    "終端是房間裡的設備，不是筆記本：深色直角面板、四周露出暗化的房間；頂端列出設備實際條件（供電／媒介／憑證），缺一項就停用對應動作並寫原因。",
    "左欄＝本機檔案（只列這台機器真的有的），右側＝內容與動作。一般查閱世界暫停；對峙與 R28 已啟動的遠端處理照房規計時，標題列會寫「計時中」。",
    "終端裡不能開筆記本（按 Tab 給灰字）；讀過的內容自動寫成筆記摘要。Esc＝取消未提交操作，再按＝關閉終端回原房。"])
term_frame(f, "R14 值班終端　／　檔案查證")
for i, (n, st) in enumerate([("排程_0612.log", "已讀"), ("門禁回執_A", ""), ("廣播檔_03.wav", ""), ("維修單_11", "已讀"), ("加密檔（憑證不足）", "停用")]):
    y = 230 + i * 72
    if i == 1: f.R(196, y - 6, 700, y + 62, outline=FOCUS, width=4)
    f.R(200, y, 696, y + 56, fill=(24, 36, 48), outline=TLINE)
    f.T(220, y + 28, n, 24, fill=TDIM if st == "停用" else TTXT, anchor="lm"); f.T(680, y + 28, st, 20, fill=TDIM, anchor="rm")
f.T(200, 620, "停用列可以選到並看原因：", 20, fill=TDIM); f.T(200, 652, "「需要主管憑證」", 22, fill=TTXT)
f.R(740, 230, 1720, 700, fill=(24, 36, 48), outline=TLINE)
f.T(770, 266, "門禁回執_A", 26, "Bold", fill=TTXT, anchor="lm")
for k in range(6): f.R(770, 320 + k * 48, 1600 - (k % 3) * 160, 340 + k * 48, fill=(50, 66, 80))
f.T(770, 640, "原文逐段捲動；字級跟隨設定", 20, fill=TDIM)
for i, (t, on) in enumerate([("比對時間", True), ("輸出到喇叭（需供電）", True), ("開門（需門禁權限）", False)]):
    x0 = 740 + i * 330
    f.R(x0, 730, x0 + 310, 790, fill=(36, 52, 66) if on else TPANEL, outline=TTXT if on else TDIM, width=2)
    f.T(x0 + 155, 760, t, 22, "Bold" if on else "Regular", fill=TTXT if on else TDIM, anchor="mm")
f.R(160, 900, 1760, 940, fill=TPANEL, outline=TLINE); f.T(200, 920, "主管權限層（R16 起才出現這一列）　V／LB＋RB", 20, fill=TDIM, anchor="lm")
hintbar(f, [("方向鍵／左搖桿", "移動"), ("E／A", "開啟・執行"), ("Esc／B", "取消・關閉"), ("Start", "暫停")])
f.rulers([0, 160, 200, 696, 740, 1760, 1920], [0, 100, 196, 230, 700, 790, 900, 960, 1080])
f.save("35_terminal.png")

# ===== 36 主管權限層 =====
f = Frame("36　現場終端：主管權限層（R16 起）", legend=[
    "和筆記頁結構完全不同：直角欄位、舊式內控編號、無彩底。只列這台終端目前可處理的訊號編號與狀態，不補姓名。",
    "動作文字一律「核可關閉訊號」。按住 2.5 秒（小花 4.0 秒）逐字填滿簽核列；前 1 秒只亮欄位，放開立即取消；不另跳「你確定嗎？」。",
    "完成時恐慌歸零並寫入目標 ID，不扣任何數值。完成後不顯示成功、不播獎勵音，只留空白框。"])
term_frame(f, "R16 主管控制台　／　主管權限層", ("供電 正常", "媒介 已插入", "憑證 主管"))
f.T(200, 240, "編號", 22, "Bold", fill=TDIM, anchor="lm"); f.T(560, 240, "狀態", 22, "Bold", fill=TDIM, anchor="lm"); f.T(1000, 240, "處理", 22, "Bold", fill=TDIM, anchor="lm")
rows = [("KS-07-114", "訊號持續", 0.6), ("KS-07-121", "訊號持續", None), ("　", "（空白）", "blank")]
for i, (code, st, p) in enumerate(rows):
    y = 270 + i * 120
    f.R(200, y, 1720, y + 100, outline=FOCUS if i == 0 else TLINE, width=4 if i == 0 else 1)
    if p == "blank":
        f.R(220, y + 20, 520, y + 80, outline=TDIM); f.T(560, y + 50, st, 24, fill=TDIM, anchor="lm"); continue
    f.T(220, y + 50, code, 26, "Bold", fill=TTXT, anchor="lm"); f.T(560, y + 50, st, 24, fill=TTXT, anchor="lm")
    f.R(1000, y + 26, 1690, y + 74, outline=TTXT, width=2)
    if p: f.R(1003, y + 29, 1003 + 684 * p, y + 71, fill=(70, 86, 98))
    f.T(1020, y + 50, "核可關閉訊號" + ("　…按住中" if p else ""), 24, "Bold", fill=TTXT, anchor="lm")
f.T(200, 640, "簽核列逐字填滿，放開＝取消、什麼都不扣；完成的列只留空白框，沒有成功字樣", 20, fill=TDIM)
f.R(200, 700, 1720, 860, outline=TLINE); f.T(230, 740, "長按時間", 22, "Bold", fill=TTXT, anchor="lm")
f.T(230, 790, "一般 2.5 秒（恐慌歸零）　小花 4.0 秒（四階段抹除）", 22, fill=TTXT, anchor="lm")
f.T(230, 830, "完成前任何時候放開都能取消", 20, fill=TDIM, anchor="lm")
hintbar(f, [("↑↓／左搖桿", "選列"), ("按住 E／A", "核可"), ("Esc／B", "離開權限層")])
f.rulers([0, 200, 560, 1000, 1720, 1920], [0, 270, 370, 390, 490, 700, 860, 1080])
f.save("36_terminal_admin.png")

# ===== 37 R31 五列鑑識 =====
f = Frame("37　現場終端：R31 本地鑑識（五列）", legend=[
    "五列固定：帳號／簽勢／時間／門端回執／下行方向。每列左邊是原欄引用，中間是比對來源，右邊是玩家選的判讀；選了不即時判對錯。",
    "「近看」回到同一列的設備近景；R29、R25 已核的來源可以就地回查（覆層），不必離開終端。右側「備份區」放冷備份讀到的片段。",
    "鑑識座顯示「本地工作階段穩定」：屬安全敘事區，不提供安定回復。五列都填完後才亮「提交核驗」；錯誤只標出不成立的列，不扣資源。"])
term_frame(f, "R31 本地鑑識終端　／　五列核驗", ("供電 正常", "媒介 冷備份", "本地工作階段穩定"))
heads = [("列", 200), ("原欄", 380), ("比對來源", 760), ("判讀", 1100)]
for t, x in heads: f.T(x, 230, t, 22, "Bold", fill=TDIM, anchor="lm")
for i, n in enumerate(["帳號", "簽勢", "時間", "門端回執", "下行方向"]):
    y = 256 + i * 96
    f.R(196, y, 1420, y + 84, outline=FOCUS if i == 2 else TLINE, width=4 if i == 2 else 1)
    f.T(216, y + 42, n, 24, "Bold", fill=TTXT, anchor="lm")
    f.R(380, y + 14, 740, y + 70, fill=(24, 36, 48), outline=TLINE); f.T(396, y + 42, "原欄文字", 20, fill=TTXT, anchor="lm")
    f.R(760, y + 14, 1080, y + 70, fill=(24, 36, 48), outline=TLINE); f.T(776, y + 42, "來源（R25 已核）" if i == 2 else "來源", 20, fill=TTXT, anchor="lm")
    filled = i < 3
    f.R(1100, y + 14, 1400, y + 70, fill=(36, 52, 66) if filled else TPANEL, outline=TTXT if filled else TDIM)
    f.T(1116, y + 42, "已選判讀" if filled else "未選", 20, fill=TTXT if filled else TDIM, anchor="lm")
f.R(1450, 230, 1720, 740, outline=TLINE); f.T(1470, 262, "備份區", 24, "Bold", fill=TTXT, anchor="lm")
for k in range(4): f.R(1470, 300 + k * 90, 1700, 370 + k * 90, fill=(24, 36, 48), outline=TLINE); f.T(1486, 335 + k * 90, f"片段 {k + 1}", 20, fill=TTXT, anchor="lm")
f.R(196, 760, 1420, 840, fill=(24, 36, 48), outline=TLINE); f.T(216, 800, "末格：最後責任（R31 終軌，見 19）", 22, fill=TDIM, anchor="lm")
f.R(1450, 770, 1720, 830, outline=TDIM); f.T(1585, 800, "提交核驗（3／5）", 22, fill=TDIM, anchor="mm")
hintbar(f, [("方向鍵／左搖桿", "移動"), ("E／A", "選判讀"), ("R／X", "回查來源"), ("F／Y", "近看設備"), ("Esc／B", "返回")])
f.rulers([0, 196, 380, 760, 1100, 1420, 1720, 1920], [0, 256, 736, 760, 840, 1080])
f.save("37_terminal_r31.png")

# ===== 38 SIGNAL_GAMBIT 抽屜 =====
f = Frame("38　訊號博弈精簡抽屜（SIGNAL_GAMBIT・世界不暫停）", legend=[
    "只在站在可操作的現場設備前時，從右側拉出 560 寬抽屜；左邊房間照常進行，怨靈靠剪影大小、波形密度與聲音逼近，不顯示倒數。",
    "上＝辨識結果（只隨已知資訊增加）；中＝5–7 個本地可用訊號，可捲動，不把正解排第一；下＝「播放」簽核列（按住 0.6 秒）。播錯恐慌 +1，同一輪連錯兩次即結束該輪、退回安全位。",
    "Esc 第一次只收起抽屜，再按才是真正暫停；離開設備或進掩蔽位自動收起。播錯只寫「[系統] 回應未被接受。訊號狀態改變。」不跳答錯視窗。"])
scene(f, 0.7)
f.R(500, 260, 640, 760, fill=(30, 30, 34)); f.T(570, 240, "剪影（越近越大）", 18, fill=WG, anchor="mm")
f.R(1296, 64, 1856, 1000, fill=TPANEL, outline=TLINE, width=2)
f.T(1320, 104, "現場設備：值班廣播台", 24, "Bold", fill=TTXT, anchor="lm")
f.R(1320, 140, 1832, 260, outline=TLINE); f.T(1336, 166, "辨識結果", 20, "Bold", fill=TDIM, anchor="lm")
f.T(1336, 210, "人聲・女性・重複叫號", 24, fill=TTXT, anchor="lm")
for i in range(6):
    y = 284 + i * 92
    f.R(1320, y, 1808, y + 80, fill=(24, 36, 48), outline=FOCUS if i == 2 else TLINE, width=4 if i == 2 else 1)
    f.L([(1336 + k * 12, y + 40 + (12 if k % 2 else -12)) for k in range(8)], fill=TTXT, width=2)
    f.T(1450, y + 26, f"訊號名稱 {i + 1}", 24, "Bold", fill=TTXT, anchor="lm"); f.T(1450, y + 58, "取得地點", 18, fill=TDIM, anchor="lm")
f.R(1816, 284, 1828, 830, fill=(24, 36, 48)); f.R(1816, 300, 1828, 600, fill=TLINE)
f.R(1320, 850, 1832, 970, outline=TLINE)
f.R(1336, 866, 1816, 910, outline=TTXT, width=2); f.R(1339, 869, 1339 + 474 * 0.4, 907, fill=(70, 86, 98))
f.T(1352, 888, "播放：訊號名稱 3（按住）", 22, "Bold", fill=TTXT, anchor="lm")
sub(f, "[廣播／右側]", "……下一位。", 900)
hintbar(f, [("↑↓／左搖桿", "選訊號"), ("按住 E／A", "播放"), ("Esc／B", "收起抽屜"), ("Start", "暫停")])
f.hdim(1296, 1856, 1040, "560")
f.rulers([0, 1296, 1856, 1920], [0, 64, 140, 260, 284, 850, 970, 1000, 1080])
f.save("38_signal_gambit.png")

# ===== 39 FROZEN =====
f = Frame("39　凝固瞬間（FROZEN）", legend=[
    "方向鍵／十字鍵只換熱點；A D／左搖桿／拖曳背景只負責橫捲（寬構圖才有）——兩件事不共用輸入。縮放 100%–180% 以焦點為中心；R／R3 重設視角（R3 只在這裡用）。",
    "熱點選取後在旁邊開小卡：短訊號＋來源標籤；不顯示熱點總數與已查看數。讀完只保存查證，回到現時仍要在原門端／機械操作。",
    "這裡可以按 B／View 開筆記本的調查分頁（凝固保持）；Tab 只開證據快捷。Esc／右鍵先關上層，再按才退出凝固（反向淡化回實景）。放大與捲動不計時。"])
scene(f, 0.75, "場景（凝固・靜止過去）")
f.T(96, 96, "凝固", 28, "Bold", fill=WH, anchor="lm")
f.R(1640, 80, 1856, 112, outline=WH); f.R(1642, 82, 1642 + 212 * 0.4, 110, fill=WG); f.T(1748, 136, "縮放 140%", 20, fill=WH, anchor="mm")
f.E(952, 632, 968, 648, fill=WH); f.R(900, 590, 1020, 690, outline=FOCUS, width=4)
f.R(1040, 520, 1500, 700, fill=(0, 0, 0), outline=WH)
f.T(1060, 548, "[小花殘留訊號]", 22, "Bold", fill=WH, anchor="lm"); f.T(1060, 596, "短訊號一句", 26, fill=WH, anchor="lm")
f.T(1060, 640, "來源：桌面刻痕", 20, fill=WG, anchor="lm"); f.T(1060, 676, "E 看第二層（回訪新增）", 18, fill=WG, anchor="lm")
hintbar(f, [("方向鍵／十字鍵", "選熱點"), ("A D／左搖桿", "捲動"), ("滾輪／RT LT", "縮放"), ("R／R3", "重設"), ("B／View", "調查分頁"), ("Esc／B", "退出")])
f.rulers([0, 900, 1040, 1500, 1640, 1856, 1920], [0, 80, 520, 700, 1016, 1080])
f.save("39_frozen.png")

# ===== 40 STEALTH =====
f = Frame("40　絕對靜默與潛行（STEALTH）", legend=[
    "噤聲者 ACTIVE 時，一般探索提示、感知標籤在 250 ms 內熄滅；字幕、非聲音危險提示、屏息提示、暫停不消失。",
    "指定段落左下保留無聲的「現場聽覺帶」：波形＋方向字幕，不是敵人位置或距離條；設定可關。屏息不顯示數字，只用手抖、視野輕縮與文字。",
    "潛行中不能開筆記本或調查分頁（按了給灰字）；Esc 直接暫停，所有計時停止，回來時停在恢復確認。"])
scene(f, 0.5)
f.R(64, 840, 560, 960, fill=(0, 0, 0), outline=WG)
f.T(84, 866, "現場聽覺帶", 18, fill=WG, anchor="lm")
f.L([(84 + k * 14, 912 + (18 if k % 3 == 0 else (-14 if k % 3 == 1 else 4))) for k in range(32)], fill=WH, width=2)
f.T(84, 944, "[門外／右側] 腳步接近", 20, fill=WH, anchor="lm")
f.T(960, 520, "[屏息接近極限]", 30, "Bold", fill=WH, anchor="mm")
sub(f, "[樓上]", "有東西被拖過地面。")
f.R(1300, 760, 1856, 816, fill=(0, 0, 0)); f.T(1316, 788, "潛行中不能翻筆記本", 24, fill=WG, anchor="lm")
f.T(1316, 834, "按 Tab 時的灰字（2 秒淡出）", 18, fill=WG, anchor="lm")
hintbar(f, [("Space／RT", "屏息"), ("Q／LT", "潛行感知"), ("Esc／Start", "暫停")])
f.rulers([0, 64, 560, 1300, 1856, 1920], [0, 840, 960, 1080])
f.save("40_stealth.png")

# ===== 41 FINALE =====
f = Frame("41　終幕 R32：場景裡的五種行動（FINALE_ACTION）", legend=[
    "不列 A–E 選單、不給善惡分數：五路落在房間裡四個物件——終端責任頁（承擔／隱瞞兩種處理）、門邊紙、空椅、主管控制器；先完成雙揭露與三拍防禦才出現。",
    "按 E 打開「後果預覽」（人物／封鎖／資料／回返）；預覽中 ←→ 只切承擔／隱瞞、不移物件焦點，Esc 收回後才回到選物件。空椅（D）回返欄明寫「不執行本次回返」。",
    "按住 1.2 秒提交（或設定改成再按一次確認）；提交前 Esc＝取消 setup，提交後不能反悔、存檔保存這筆交易。"])
scene(f, 0.65)
objs = [("終端責任頁", 1380, 470), ("門邊紙", 400, 520), ("空椅", 760, 700), ("主管控制器", 1500, 640)]
for i, (n, x, y) in enumerate(objs):
    f.E(x - 8, y - 8, x + 8, y + 8, fill=WH); f.R(x - 50, y - 40, x + 50, y + 40, outline=FOCUS if i == 0 else WH, width=4 if i == 0 else 2)
    f.T(x, y + 60, n, 22, fill=WH, anchor="mm")
f.R(1240, 120, 1856, 380, fill=(0, 0, 0), outline=WH)
f.R(1236, 116, 1860, 384, outline=FOCUS, width=4)
f.T(1264, 152, "終端責任頁　後果預覽　◀ 承擔 ▶", 24, "Bold", fill=WH, anchor="lm")
f.T(1840, 152, "預覽中", 20, "Bold", fill=FOCUS, anchor="rm")
for k, (a, b) in enumerate([("人物", "……"), ("封鎖", "……"), ("資料", "……"), ("回返", "執行本次回返")]):
    f.T(1264, 200 + k * 40, a, 22, "Bold", fill=WG, anchor="lm"); f.T(1360, 200 + k * 40, b, 22, fill=WH, anchor="lm")
f.R(64, 120, 620, 300, fill=(0, 0, 0), outline=WG)
f.T(84, 152, "空椅　後果預覽（另一例）", 22, "Bold", fill=WH, anchor="lm")
f.T(84, 200, "回返", 22, "Bold", fill=WG, anchor="lm"); f.T(180, 200, "不執行本次回返（明寫）", 22, fill=WH, anchor="lm")
f.T(84, 250, "其他三欄同樣列出", 20, fill=WG, anchor="lm")
hold_bar(f, 1240, 860, 616, "按住提交（1.2 秒）", 0.3)
hintbar(f, [("預覽中 ←→", "承擔／隱瞞"), ("按住 E／A", "提交"), ("Esc／B", "收回預覽（回到選物件）")])
f.rulers([0, 64, 620, 1240, 1856, 1920], [0, 120, 300, 380, 860, 990, 1080])
f.save("41_finale.png")

# ===== 42 PAUSE =====
f = Frame("42　暫停選單（PAUSE）", legend=[
    "當前場景暗化靜格（180 ms），左側一欄六項：返回遊戲、儲存進度、讀取進度、訊息紀錄、設定、返回主選單。開啟時焦點在「返回遊戲」（圖中示範已選「儲存進度」）。",
    "不能保存時「儲存進度」仍可選，選了寫「將於狀態穩定後保存。」並在下一個安全狀態自動完成。返回主選單前先嘗試保存，不行就列出最近自動存檔。",
    "Esc／B／Start 都回遊戲；所有限時事件停止，回到遊戲時若原本在計時，先停在「恢復確認」，不自動跑表。"])
scene(f, 0.35)
f.R(96, 120, 620, 960, fill=(20, 20, 22), outline=WG)
f.T(140, 180, "暫停", 40, "Bold", fill=WH, anchor="lm")
for i, n in enumerate(["返回遊戲", "儲存進度", "讀取進度", "訊息紀錄", "設定", "返回主選單"]):
    y = 260 + i * 100
    if i == 1: f.R(130, y - 8, 586, y + 76, outline=FOCUS, width=4)
    f.R(136, y, 580, y + 68, fill=(36, 36, 40), outline=WG); f.T(164, y + 34, n, 30, "Bold" if i == 1 else "Regular", fill=WH, anchor="lm")
f.T(700, 320, "將於狀態穩定後保存。", 28, fill=WH, anchor="lm")
f.T(700, 362, "（選「儲存進度」但目前不能寫入時）", 20, fill=WG, anchor="lm")
f.R(700, 460, 1500, 700, fill=(20, 20, 22), outline=WG)
f.T(724, 496, "返回主選單：目前無法寫入", 26, "Bold", fill=WH, anchor="lm")
f.T(724, 546, "最近自動保存：第五幕｜R25 中控會議室　21:14", 22, fill=WH, anchor="lm")
f.R(724, 600, 1060, 660, outline=WH, width=2); f.T(892, 630, "等安全點再保存", 22, "Bold", fill=WH, anchor="mm")
f.R(1080, 600, 1476, 660, outline=WG); f.T(1278, 630, "直接退出", 22, fill=WH, anchor="mm")
hintbar(f, [("↑↓／左搖桿", "移動"), ("E／A", "選擇"), ("Esc／B／Start", "回遊戲")])
f.rulers([0, 96, 620, 700, 1500, 1920], [0, 120, 260, 828, 960, 1080])
f.save("42_pause.png")

# ===== 43 讀檔 =====
f = Frame("43　讀取進度與存檔槽", legend=[
    "每槽四行：幕＋房間／遊玩時間／日期／自動或手動。不顯示結局傾向、抹除次數、證據百分比或隱藏旗標。",
    "損壞槽不刪，改顯示可恢復的上一份自動檔時間；新遊戲覆寫有內容的槽才確認，一般讀檔不額外警告。",
    "手動存檔可在一般探索、安全點、筆記本與無計時文件頁使用；敵人移動、長按中、轉場中選了會延後到安全狀態。"])
scene(f, 0.35)
f.T(96, 110, "讀取進度", 40, "Bold", fill=WH, anchor="lm")
slots_ = [("第五幕｜R25 中控會議室", "03:42:18", "2026-09-08 21:14", "自動保存"), ("第五幕｜R24 檔案室", "03:20:05", "2026-09-08 20:51", "手動保存"),
          ("（損壞）", "可恢復：上一份自動檔 20:40", "", "恢復"), ("空槽", "", "", "")]
for i, (a, b, c, d) in enumerate(slots_):
    y = 170 + i * 200
    if i == 0: f.R(90, y - 6, 1006, y + 186, outline=FOCUS, width=4)
    f.R(96, y, 1000, y + 180, fill=(30, 30, 34), outline=WG)
    photo(f, 116, y + 20, 356, y + 160, "")
    f.T(380, y + 40, a, 28, "Bold", fill=WH, anchor="lm"); f.T(380, y + 84, b, 24, fill=WH, anchor="lm")
    f.T(380, y + 124, c, 22, fill=WG, anchor="lm"); f.T(980, y + 40, d, 22, fill=WG, anchor="rm")
hintbar(f, [("↑↓／左搖桿", "選槽"), ("E／A", "讀取"), ("Esc／B", "返回")])
f.rulers([0, 96, 380, 1000, 1920], [0, 170, 350, 370, 950, 1080])
f.save("43_load.png")

# ===== 45 控制器中斷 =====
f = Frame("45　控制器中斷與恢復確認", legend=[
    "控制器中斷、視窗失焦或從暫停回來時，如果原本在計時（對峙、長按、屏息），先停在這個確認畫面，不自動開始跑表。",
    "畫面寫明中斷前在做什麼與目前綁定的輸入；按住模式要重新按住並維持，切換模式要重新確認。暫停期間排入的點擊與重複按鍵全部清掉。",
    "鍵盤隨時可接手（不自動回主選單）；確認鍵由這個畫面消耗，不會穿透成開關、移動或提交。"])
scene(f, 0.35)
f.R(460, 300, 1460, 780, fill=(20, 20, 22), outline=WH, width=2)
f.T(960, 360, "控制器已中斷", 36, "Bold", fill=WH, anchor="mm")
f.T(960, 430, "中斷前：屏息中（計時已停止）", 26, fill=WH, anchor="mm")
f.T(960, 480, "重新連接控制器，或用鍵盤繼續。", 24, fill=WG, anchor="mm")
f.R(560, 560, 1360, 640, outline=WH, width=2); f.R(563, 563, 563 + 794 * 0.25, 637, fill=(80, 80, 76))
f.T(960, 600, "按住 Space 重新屏息後繼續", 26, "Bold", fill=WH, anchor="mm")
f.R(760, 680, 1160, 740, outline=WG); f.T(960, 710, "放棄這次屏息", 24, fill=WH, anchor="mm")
f.rulers([0, 460, 560, 1360, 1460, 1920], [0, 300, 560, 640, 780, 1080])
f.save("45_resume.png")
exec(open(os.path.join(HERE, "wire8_pages.py"), encoding="utf-8").read())
print("done")
