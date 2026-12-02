def cursor(f, x, y, col=WH):
    f.P([(x, y), (x, y + 40), (x + 11, y + 30), (x + 19, y + 47), (x + 26, y + 44), (x + 18, y + 27), (x + 31, y + 27)], fill=col, outline=(0, 0, 0))

# ===== 49 滑鼠總表 =====
f = Frame("49　滑鼠操作總表：每種滑鼠動作在各模式做什麼", legend=[
    "規格 3.1：左鍵＝確認，右鍵＝感應（探索），沒有中鍵、雙擊或連點。所以探索中右鍵不會返回或暫停，只用滑鼠的玩家要從右下角的鈕叫出選單（見 50）。",
    "其他模式右鍵一律「退一層」，跟 Esc 一樣；在最外層按右鍵會關掉該介面（筆記本、終端），但不會一路退到暫停。",
    "滾輪只捲動內容或縮放，不翻頁、不切分頁；翻頁和切分頁都靠點頁角或頁籤，避免邊捲邊不小心翻走。藍字列＝新定（規格未寫）。"])
MODES = ["探索", "筆記本", "終端", "凝固", "訊號抽屜", "潛行", "終幕"]
ROWS = [
    ("左鍵　點一下", ["查看・走出口", "選取・頁籤・頁角", "開啟・執行", "看熱點", "選訊號", "互動・換掩體", "選物件＝開預覽"], False),
    ("左鍵　按住", ["凝神 0.8 秒", "拖曳卡片", "按住簽核列", "拖曳背景＝捲動", "按住播放", "按住屏息鈕", "按住提交鈕"], False),
    ("右鍵", ["感應（短按）", "退一層", "退一層", "退出凝固", "收起抽屜", "潛行感知", "收回預覽"], False),
    ("拖曳中按右鍵", ["—", "放回原位", "—", "—", "—", "—", "—"], True),
    ("滾輪", ["—", "捲動內容", "捲動清單", "縮放", "—", "—", "—"], False),
    ("游標停留", ["顯示動詞", "移焦點", "移焦點", "移焦點", "移焦點", "顯示動詞", "移焦點"], True),
    ("右下角落鈕", ["筆記本・選單", "選單", "選單", "選單", "選單", "選單", "選單"], True),
    ("畫面上的鈕", ["—", "×・本題／全部", "近看・主管權限", "－ ＋ 重設", "—", "屏息", "承擔／隱瞞"], True),
]
MODES.append("文件")
for r, v in zip(ROWS, ["原圖／轉錄・頁角", "—", "關文件", "—", "捲動", "移焦點", "選單", "原圖／轉錄・×"]): r[1].append(v)
KX, CW, RH = 96, 184, 76
f.R(KX, 76, 1824, 76 + RH, fill=TABON, outline=LINE)
f.T(KX + 16, 76 + RH / 2, "滑鼠動作", 22, "Bold", anchor="lm")
for j, m in enumerate(MODES): f.T(KX + 250 + j * CW + CW / 2, 76 + RH / 2, m, 24, "Bold", anchor="mm")
for i, (k, cells, new) in enumerate(ROWS):
    y = 76 + (i + 1) * RH
    f.R(KX, y, 1824, y + RH, fill=CARD, outline=LINE)
    f.T(KX + 16, y + RH / 2, k, 22, "Bold", fill=BLUE if new else INK, anchor="lm")
    for j, c in enumerate(cells):
        x = KX + 250 + j * CW
        f.L([(x, y), (x, y + RH)], fill=(200, 196, 186))
        sz = 22 if f.tw(c, 22) <= CW - 12 else 18
        f.T(x + CW / 2, y + RH / 2, c, sz, "Regular", fill=(170, 170, 170) if c == "—" else INK, anchor="mm")
yb = 76 + RH * 9
f.R(KX, 76, 1824, yb, outline=INK, width=2)
f.T(KX + 16, yb + 30, "（藍字列＝新定）", 20, fill=BLUE, anchor="lm")
rules = ["・游標和鍵盤焦點只有一個：滑鼠移動才讓焦點跟著游標；按任何方向鍵，焦點從游標所在的那一項接著走，不跳回第一項。",
         "・按住中游標滑出目標不取消（規格不要求精準軌跡），只有放開才取消；完成前右鍵＝取消，不扣資源。",
         "・所有拖曳都可改成「點來源 → 點目標 → 點確認」；R31 最後一張卡則是點選後按住左鍵 2.0 秒。"]
for i, r in enumerate(rules): f.T(KX, yb + 76 + i * 44, r, 22, anchor="lm")
f.save("49_mouse_keymap.png")

# ===== 50 探索：滑鼠的入口與提示 =====
f = Frame("50　探索 HUD：只用滑鼠時的入口與提示", legend=[
    "右下角落鈕「筆記本／選單」只在滑鼠移動後出現，游標靜止 3 秒淡出；用鍵盤或手把時永遠不出現。它補的是只用滑鼠沒辦法按 Tab 和 Esc 的缺口。",
    "游標停在熱點上，旁邊顯示動詞＋滑鼠鍵（查看・按住凝神），不寫答案；離開熱點立刻收掉。出口用開口箭頭，點一下就換定點畫面。",
    "提示列跟著最後一次有意義的輸入換：滑鼠時寫「左鍵／按住左鍵／右鍵」，微移滑鼠不會把手把提示搶走（規格 3.4）。潛行中角落鈕只剩「選單」。"])
scene(f)
stab(f)
f.E(944, 80, 976, 112, outline=WH, width=3)
# 熱點＋懸停
f.E(1500, 520, 1540, 560, outline=WH, width=3); f.E(1514, 534, 1526, 546, fill=WH)
f.R(1556, 470, 1856, 560, fill=(20, 20, 22), outline=WH, width=2)
f.T(1576, 496, "鐵櫃", 24, "Bold", fill=WH, anchor="lm")
x = keycap(f, 1576, 534, "左鍵", True); f.T(x - 4, 534, "查看", 20, fill=WH, anchor="lm")
x = keycap(f, x + 40, 534, "按住", True); f.T(x - 4, 534, "凝神", 20, fill=WH, anchor="lm")
cursor(f, 1522, 548)
# 出口
f.P([(380, 520), (420, 560), (380, 600)], outline=WH, width=3); f.T(436, 560, "出口", 22, fill=WH, anchor="lm")
# 角落鈕
for i, t in enumerate(["筆記本", "選單"]):
    x0 = 1540 + i * 166
    f.R(x0, 954, x0 + 150, 1012, fill=(20, 20, 22), outline=WH, width=2)
    f.T(x0 + 75, 983, t, 24, "Bold", fill=WH, anchor="mm")
f.T(1856, 930, "滑鼠移動才出現・靜止 3 秒淡出", 20, fill=WG, anchor="rm")
hintbar(f, [("左鍵", "查看・走出口"), ("按住左鍵", "凝神"), ("右鍵", "感應")])
f.rulers([0, 380, 1500, 1856, 1920], [0, 470, 560, 954, 1012, 1080])
f.save("50_mouse_world.png")

# ===== 51 各模式畫面上的滑鼠鈕 =====
f = Frame("51　各模式畫面上的滑鼠鈕（鍵盤／手把也能選到，焦點照常經過）", legend=[
    "左上筆記本：頁籤可點、右上 × 關閉、下方頁角 ‹ › 翻頁；拿起卡片時頁角和頁籤變灰（同鍵盤規則）。右上終端：設備條件可點＝近看，「主管權限」點一下進權限層。",
    "左下凝固：右下角固定「－ 120% ＋ 重設」，滾輪也能縮放；拖曳背景捲動時游標變成手形，點熱點不會誤觸捲動（移動 8 px 以內算點擊）。",
    "右下潛行：一般 HUD 熄滅，只留字幕、屏息鈕與角落「選單」；按住屏息鈕＝Space／RT，按住時游標滑出不鬆手。簽核列一律放開才取消。"])
f.R(0, 0, 1919, 1079, fill=(40, 42, 46))
PAN = [(96, 96, 944, 520, "筆記本"), (976, 96, 1824, 520, "終端"), (96, 552, 944, 960, "凝固"), (976, 552, 1824, 960, "潛行")]
for x0, y0, x1, y1, n in PAN:
    f.R(x0, y0, x1, y1, fill=SCENE, outline=WH, width=2)
    f.T(x0 + 16, y0 + 24, n, 22, "Bold", fill=WG, anchor="lm")
# 筆記本
f.R(140, 196, 900, 496, fill=PAPER, outline=LINE, width=2)
TOPS = ["觀察", "路線", "調查", "訊號庫", "紀錄"]
for i, t in enumerate(TOPS):
    f.R(150 + i * 148, 164, 290 + i * 148, 196, fill=TABON if t == "調查" else TABOFF, outline=LINE)
    f.T(220 + i * 148, 180, f"{i + 1} {t}", 20, "Bold" if t == "調查" else "Regular", anchor="mm")
f.R(852, 206, 892, 246, outline=INK, width=2); f.T(872, 226, "×", 26, "Bold", anchor="mm")
f.T(160, 280, "（調查頁內容）", 22, fill=GREY, anchor="lm")
f.R(160, 430, 220, 470, outline=INK, width=2); f.T(190, 450, "‹", 28, "Bold", anchor="mm")
f.R(820, 430, 880, 470, outline=INK, width=2); f.T(850, 450, "›", 28, "Bold", anchor="mm")
f.T(520, 450, "第 3 頁／7", 20, fill=GREY, anchor="mm")
cursor(f, 868, 228, INK)
# 終端
f.R(1010, 150, 1790, 480, fill=TPANEL, outline=TLINE, width=2)
for i, t in enumerate(["供電 正常", "媒介 已插入", "憑證 一般"]):
    f.R(1030 + i * 170, 166, 1186 + i * 170, 204, outline=TLINE); f.T(1108 + i * 170, 185, t, 18, fill=TTXT, anchor="mm")
f.T(1030, 226, "點設備條件＝近看", 18, fill=TDIM, anchor="lm")
f.R(1560, 166, 1770, 204, fill=(30, 45, 60), outline=TTXT, width=2); f.T(1665, 185, "主管權限", 20, "Bold", fill=TTXT, anchor="mm")
hold_bar(f, 1030, 300, 740, "核可：按住左鍵（放開即取消）", 0.55)
cursor(f, 1460, 318)
f.T(1030, 400, "游標滑出簽核列不取消；完成前右鍵＝取消。", 20, fill=TTXT, anchor="lm")
# 凝固
f.R(130, 600, 910, 920, fill=(70, 74, 80))
f.E(400, 720, 440, 760, outline=WH, width=3); f.E(414, 734, 426, 746, fill=WH)
for i, t in enumerate(["－", "120%", "＋", "重設"]):
    xs = [620, 680, 770, 830][i]; w = [48, 80, 48, 70][i]
    f.R(xs, 862, xs + w, 904, fill=(20, 20, 22), outline=WH); f.T(xs + w / 2, 883, t, 20, "Bold", fill=WH, anchor="mm")
f.T(150, 640, "拖曳背景＝橫捲（游標變手形）", 20, fill=WH, anchor="lm")
# 潛行
f.R(1010, 600, 1790, 920, fill=(18, 18, 20))
f.R(1240, 700, 1560, 740, fill=(0, 0, 0)); f.T(1400, 720, "［遠處腳步停下］", 22, fill=WH, anchor="mm")
f.R(1310, 800, 1490, 850, fill=(30, 30, 34), outline=WH, width=2); f.T(1400, 825, "按住屏息", 22, "Bold", fill=WH, anchor="mm")
f.R(1650, 868, 1770, 908, fill=(20, 20, 22), outline=WH); f.T(1710, 888, "選單", 20, "Bold", fill=WH, anchor="mm")
cursor(f, 1420, 830)
f.rulers([0, 96, 944, 1824, 1920], [0, 96, 520, 552, 960, 1080])
f.save("51_mouse_widgets.png")

exec(open(os.path.join(HERE, "wire10_pages.py"), encoding="utf-8").read())
