from PIL import Image, ImageDraw, ImageFont
import sys, os
OUT = sys.argv[1]
F = os.environ.get("WIRE_FONT_DIR", os.path.expandvars("%LOCALAPPDATA%/Microsoft/Windows/Fonts/")).rstrip("/\\") + "/"
_fc = {}
def font(sz, w="Regular"):
    k = (int(sz), w)
    if k not in _fc: _fc[k] = ImageFont.truetype(F + f"NotoSansCJKtc-{w}.otf", int(sz))
    return _fc[k]
PAPER = (236, 231, 218); INK = (60, 60, 60); LINE = (120, 120, 120); CARD = (255, 253, 246)
TABOFF = (222, 214, 196); TABON = (255, 252, 240); PH = (190, 190, 190)
RED = (200, 40, 40); BLUE = (30, 90, 200); SAFE = (0, 160, 120); FOCUS = (230, 150, 0)

class Frame:
    def __init__(s, title, W=1920, H=1080, safe=64, legend=()):
        s.W, s.H, s.OX, s.OY = W, H, 150, 120
        s.im = Image.new("RGB", (W + 300, H + 120 + 60 + 44 * max(1, len(legend))), (250, 250, 250))
        s.d = ImageDraw.Draw(s.im)
        s.d.text((s.OX, 30), title, font=font(40, "Bold"), fill=INK)
        s.R(0, 0, W - 1, H - 1, fill=(70, 70, 70))
        m = round(40 * W / 1920)
        s.R(m, m, W - m, H - m, fill=PAPER, outline=LINE, width=3)
        s.safe = safe
        for i, t in enumerate(legend):
            s.d.text((s.OX, s.OY + H + 40 + i * 44), t, font=font(24), fill=INK)
    def spine(s):
        s.R(948, 40, 972, 1040, fill=(215, 208, 192))
    def safe_lines(s):
        W, H, g = s.W, s.H, s.safe
        d, OX, OY = s.d, s.OX, s.OY
        for x in range(OX + g, OX + W - g, 24):
            d.line([x, OY + g, x + 12, OY + g], fill=SAFE, width=2); d.line([x, OY + H - g, x + 12, OY + H - g], fill=SAFE, width=2)
        for y in range(OY + g, OY + H - g, 24):
            d.line([OX + g, y, OX + g, y + 12], fill=SAFE, width=2); d.line([OX + W - g, y, OX + W - g, y + 12], fill=SAFE, width=2)
    def R(s, x0, y0, x1, y1, **kw): s.d.rectangle([s.OX + x0, s.OY + y0, s.OX + x1, s.OY + y1], **kw)
    def L(s, pts, **kw): s.d.line([(s.OX + x, s.OY + y) for x, y in pts], **kw)
    def E(s, x0, y0, x1, y1, **kw): s.d.ellipse([s.OX + x0, s.OY + y0, s.OX + x1, s.OY + y1], **kw)
    def P(s, pts, **kw): s.d.polygon([(s.OX + x, s.OY + y) for x, y in pts], **kw)
    def T(s, x, y, t, sz=24, w="Regular", fill=INK, anchor="la"):
        s.d.text((s.OX + x, s.OY + y), t, font=font(sz, w), fill=fill, anchor=anchor)
    def tw(s, t, sz, w="Regular"): return s.d.textlength(t, font=font(sz, w))
    def _lab(s, cx, cy, label, col):
        w = s.d.textlength(label, font=font(20, "Bold"))
        s.d.rectangle([cx - w / 2 - 4, cy - 13, cx + w / 2 + 4, cy + 13], fill=(255, 255, 255))
        s.d.text((cx, cy), label, font=font(20, "Bold"), fill=col, anchor="mm")
    def hdim(s, x0, x1, y, label, col=RED):
        Y = s.OY + y
        s.d.line([s.OX + x0, Y, s.OX + x1, Y], fill=col, width=2)
        for x in (x0, x1): s.d.line([s.OX + x, Y - 8, s.OX + x, Y + 8], fill=col, width=2)
        s._lab(s.OX + (x0 + x1) / 2, Y, label, col)
    def vdim(s, y0, y1, x, label, col=RED):
        X = s.OX + x
        s.d.line([X, s.OY + y0, X, s.OY + y1], fill=col, width=2)
        for y in (y0, y1): s.d.line([X - 8, s.OY + y, X + 8, s.OY + y], fill=col, width=2)
        s._lab(X, s.OY + (y0 + y1) / 2, label, col)
    def rulers(s, xs, ys):
        for x in xs:
            s.d.line([s.OX + x, s.OY - 18, s.OX + x, s.OY], fill=BLUE, width=2)
            s.d.text((s.OX + x, s.OY - 22), str(x), font=font(18), fill=BLUE, anchor="mb")
        for y in ys:
            s.d.line([s.OX - 18, s.OY + y, s.OX, s.OY + y], fill=BLUE, width=2)
            s.d.text((s.OX - 24, s.OY + y), str(y), font=font(18), fill=BLUE, anchor="rm")
    def save(s, name):
        s.safe_lines(); s.im.save(os.path.join(OUT, name))

# ---------- shared pieces (1920) ----------
def tabs(f, active, dots=("觀察",)):
    x = 96
    f.T(72, 92, "◀", 22, fill=LINE, anchor="mm")
    for n in ["觀察", "路線", "調查", "訊號庫"]:
        on = n == active
        f.R(x, 64, x + 180, 120, fill=TABON if on else TABOFF, outline=LINE, width=3 if on else 1)
        f.T(x + 90, 92, n, 28, "Bold" if on else "Regular", anchor="mm")
        if n in dots: f.E(x + 156, 70, x + 172, 86, fill=RED)
        x += 192
    f.T(x + 6, 92, "▶", 22, fill=LINE, anchor="lm")
    f.T(1824, 92, "←／→ 切換分頁", 24, fill=(110, 110, 110), anchor="rm")

def chip(f, x, y, w, label, on=False, h=40, sz=24):
    f.R(x, y, x + w, y + h, fill=TABON if on else PAPER, outline=LINE, width=2 if on else 1)
    f.T(x + w / 2, y + h / 2, label, sz, "Bold" if on else "Regular", anchor="mm")
    return x + w + 9

def pager(f, x0, x1, label="第 3 頁／7"):
    f.R(x0, 960, x0 + 204, 1016, outline=LINE, fill=TABON); f.T(x0 + 102, 988, "［  上一頁", 26, anchor="mm")
    f.T((x0 + x1) / 2, 988, label, 26, "Bold", anchor="mm")
    f.R(x1 - 204, 960, x1, 1016, outline=LINE, fill=TABON); f.T(x1 - 102, 988, "下一頁  ］", 26, anchor="mm")

def photo(f, x0, y0, x1, y1, label="照片", sz=24):
    f.R(x0, y0, x1, y1, fill=PH, outline=LINE)
    f.L([(x0, y0), (x1, y1)], fill=(165, 165, 165), width=2); f.L([(x0, y1), (x1, y0)], fill=(165, 165, 165), width=2)
    if label:
        w = f.tw(label, sz)
        f.R((x0 + x1) / 2 - w / 2 - 8, (y0 + y1) / 2 - sz * 0.8, (x0 + x1) / 2 + w / 2 + 8, (y0 + y1) / 2 + sz * 0.8, fill=PH)
        f.T((x0 + x1) / 2, (y0 + y1) / 2, label, sz, fill=(80, 80, 80), anchor="mm")

def card(f, x, y, w, h, title, meta, locked=False, sel=False, unread=False, s=1.0):
    if sel: f.R(x - 8 * s, y - 8 * s, x + w + 8 * s, y + h + 8 * s, outline=FOCUS, width=max(3, int(6 * s)))
    f.R(x, y, x + w, y + h, fill=CARD, outline=LINE, width=2)
    ph = h * 0.6
    photo(f, x + 10 * s, y + 10 * s, x + w - 10 * s, y + ph, "", 1)
    f.R(x + 16 * s, y + 16 * s, x + 52 * s, y + 52 * s, fill=(255, 255, 255), outline=LINE); f.T(x + 34 * s, y + 34 * s, "型", 20 * s, anchor="mm")
    c = 44 * s
    f.P([(x + w - c, y), (x + w, y), (x + w, y + c)], fill=(90, 90, 90) if locked else CARD, outline=LINE)
    f.T(x + 16 * s, y + ph + 12 * s, title, 28 * s, "Bold")
    f.T(x + 16 * s, y + ph + 56 * s, meta, 24 * s, fill=(90, 90, 90))
    if unread: f.E(x + w - 70 * s, y + ph + 12 * s, x + w - 48 * s, y + ph + 34 * s, fill=RED)

def card_grid(f, title="碎片庫", focus=3, locked=(4,), unread=(5, 6)):
    f.T(96, 140, title, 36, "Bold")
    f.R(244, 144, 384, 184, fill=TABON, outline=LINE, width=2); f.T(314, 164, "第一幕 ▼", 24, anchor="mm")
    cx = 400
    for n in ["全部", "文件", "照片", "聲音", "物件"]: cx = chip(f, cx, 144, 96, n, n == "全部")
    k = 0
    for r in (204, 458, 712):
        for c in (96, 519):
            k += 1
            card(f, c, r, 405, 236, f"卡片短標題 {k}", "來源房・可證明程度", locked=k in locked, sel=k == focus, unread=k in unread)
    pager(f, 96, 924)

def right_subtabs(f, active, names=("時序軌", "人物板", "已鎖定")):
    x = 996
    for n in names:
        on = n == active
        f.R(x, 136, x + 168, 188, fill=TABON if on else TABOFF, outline=LINE, width=3 if on else 1)
        f.T(x + 84, 162, n, 28, "Bold" if on else "Regular", anchor="mm"); x += 180

def bars(f, x, y, widths, h=20, gap=36):
    for i, w in enumerate(widths): f.R(x, y + i * gap, x + w, y + i * gap + h, fill=(205, 200, 188))

def hint(f, text, x=996): f.T(x, 988, text, 26, anchor="lm")

def base1920(title, legend):
    f = Frame(title, legend=legend); f.spine(); return f

# ================= A 調查頁 =================
f = base1920("A　調查頁：時序軌（1920 × 1080）", [
    "綠虛線＝64 px 安全區　紅／藍＝尺寸(px)　橘框＝焦點　紅點＝未讀　黑折角＝已鎖定　淡藍框＝1.25 倍吸附區",
    "做謎題時左頁標題改為「候選卡」，只列該題候選（含誘答卡），通常 1–2 頁；平常瀏覽全部時用篩選＋「第一幕 ▼」跳頁。",
    "字級：頁籤 28／區段標題 36／卡片標題 28／次要資料 24（不得再縮小）／按鍵提示 26"])
tabs(f, "調查"); card_grid(f); right_subtabs(f, "時序軌")
photo(f, 996, 204, 1396, 560, "選中卡片的放大照片", 26)
f.T(1420, 204, "卡片短標題 3", 36, "Bold")
f.T(1420, 260, "來源房：○○室", 24); f.T(1420, 296, "可證明程度：直接", 24); f.T(1420, 332, "狀態：未使用", 24)
bars(f, 1420, 384, [380, 320, 260])
f.R(1420, 504, 1660, 560, fill=TABON, outline=LINE, width=2); f.T(1540, 532, "閱讀原文", 26, anchor="mm")
for i, n in enumerate(["起因", "過程", "對照"]):
    x = 996 + i * 284
    f.T(x + 130, 596, n, 28, "Bold", anchor="mm")
    f.R(x - 28, 596, x + 288, 912, outline=(170, 200, 240), width=1)
    f.R(x, 624, x + 260, 884, outline=LINE, width=3); f.T(x + 130, 754, "空格", 26, fill=(140, 140, 140), anchor="mm")
f.R(1624, 904, 1824, 948, fill=TABON, outline=LINE, width=2); f.T(1724, 926, "提交", 26, "Bold", anchor="mm")
hint(f, "E 拿起／放下　Esc 返回　Tab 關閉")
f.hdim(96, 924, 128, "左頁內容 828"); f.hdim(996, 1824, 128, "右頁內容 828")
f.hdim(96, 501, 446, "405", BLUE); f.vdim(204, 440, 512, "236", BLUE)
f.hdim(996, 1256, 894, "260"); f.vdim(624, 884, 984, "260"); f.vdim(204, 560, 1408, "356"); f.hdim(996, 1396, 572, "400")
f.hdim(244, 384, 196, "140", BLUE); f.vdim(960, 1016, 86, "56", BLUE)
f.rulers([0, 64, 96, 501, 924, 960, 996, 1396, 1824, 1920], [0, 64, 120, 188, 204, 440, 694, 948, 1016, 1080])
f.save("A_investigation.png")

# ================= C 觀察頁 =================
f = base1920("C　觀察頁：現場原件的觀察紀錄", [
    "左頁一頁 6 列，每列 828 × 120；狀態以文字＋圖形雙重標示，不靠顏色。不顯示內部 OBS 編號、總數或收集率。",
    "右頁：原件近景（可切換原圖／轉錄）＋已讀摘記；三組故事觀察另加兩欄來源比對。核對結果只由現場檢查寫入，紙頁上沒有遠端操作按鈕。"])
tabs(f, "觀察", dots=())
f.T(96, 140, "觀察", 36, "Bold")
f.R(244, 144, 384, 184, fill=TABON, outline=LINE, width=2); f.T(314, 164, "第四幕 ▼", 24, anchor="mm")
cx = 400
for n, w in [("全部", 96), ("待核對", 120), ("已核對", 120)]: cx = chip(f, cx, 144, w, n, n == "全部")
states = [("已核對", "●"), ("待核對", "◐"), ("已讀摘記", "○"), ("已核對", "●"), ("待核對", "◐"), ("已讀摘記", "○")]
for i, (st, ic) in enumerate(states):
    y = 204 + i * 124
    if i == 1: f.R(88, y - 8, 932, y + 128, outline=FOCUS, width=6)
    f.R(96, y, 924, y + 120, fill=CARD, outline=LINE, width=2)
    photo(f, 108, y + 12, 228, y + 108, "", 1)
    f.T(248, y + 18, f"物件名稱 {i + 1}", 28, "Bold")
    f.T(248, y + 64, "實讀來源：○○室・紙本", 24, fill=(90, 90, 90))
    f.R(744, y + 38, 912, y + 82, fill=TABON, outline=LINE); f.T(828, y + 60, f"{ic} {st}", 24, anchor="mm")
    if i == 4: f.E(700, y + 50, 720, y + 70, fill=RED)
pager(f, 96, 924, "第 1 頁／3")
photo(f, 996, 204, 1824, 504, "原件近景（現場拍攝構圖）", 26)
chip(f, 1640, 216, 80, "原圖", True, 36); chip(f, 1724, 216, 88, "轉錄", False, 36)
f.T(996, 524, "物件名稱 2", 36, "Bold"); f.T(1824, 548, "◐ 待核對", 26, "Bold", anchor="rm")
f.T(996, 584, "已讀摘記", 24, "Bold", fill=(90, 90, 90)); bars(f, 996, 620, [800, 760, 520])
f.T(996, 744, "來源比對（僅三組故事觀察出現）", 24, "Bold", fill=(90, 90, 90))
for i, n in enumerate(["本人請求", "實際處理"]):
    x = 996 + i * 420
    f.R(x, 780, x + 408, 932, fill=CARD, outline=LINE, width=2); f.T(x + 16, 792, n, 26, "Bold")
    bars(f, x + 16, 840, [360, 300], gap=34)
hint(f, "E 查看原件　Esc 返回　Tab 關閉")
f.hdim(96, 924, 128, "左頁 828"); f.vdim(204, 324, 940, "120", BLUE); f.hdim(744, 912, 336, "168", BLUE)
f.vdim(204, 504, 984, "300"); f.hdim(996, 1404, 944, "408", BLUE)
f.rulers([0, 64, 96, 248, 744, 924, 996, 1404, 1824, 1920], [0, 64, 188, 204, 324, 504, 744, 780, 932, 1016, 1080])
f.save("C_observation.png")

# ================= D 訊號庫 =================
f = base1920("D　訊號庫：清單＋詳情（紙上不放播放鍵）", [
    "每列只顯示：類型圖示、訊號名稱、一段對訊號本身的描述、取得地點／來源類型；不顯示適用對象或正確答案。",
    "空白訊號＝等寬空框、無名稱無波形，只留來源錨點。新取得＝細點，讀後消失。原件查聽只能在現場通電設備進行。"])
tabs(f, "訊號庫", dots=())
f.T(96, 140, "訊號庫", 36, "Bold")
f.R(244, 144, 404, 184, fill=TABON, outline=LINE, width=2); f.T(324, 164, "最近取得 ▼", 24, anchor="mm")
cx = 420
for n, w in [("全部", 84), ("人聲", 84), ("設備", 84), ("脈衝", 84), ("未解", 84)]: cx = chip(f, cx, 144, w, n, n == "全部")
for i in range(6):
    y = 204 + i * 124
    if i == 0: f.R(88, y - 8, 932, y + 128, outline=FOCUS, width=6)
    if i == 3:
        for xx in range(96, 924, 20): f.L([(xx, y), (xx + 10, y)], fill=LINE, width=2); f.L([(xx, y + 120), (xx + 10, y + 120)], fill=LINE, width=2)
        f.L([(96, y), (96, y + 120)], fill=LINE, width=2); f.L([(924, y), (924, y + 120)], fill=LINE, width=2)
        f.T(248, y + 64, "（空白訊號）○○室・證物錨點", 24, fill=(140, 140, 140))
        continue
    f.R(96, y, 924, y + 120, fill=CARD, outline=LINE, width=2)
    f.R(108, y + 12, 228, y + 108, fill=(255, 255, 255), outline=LINE)
    import math
    f.L([(116 + k * 4, y + 60 + 30 * math.sin(k * (0.6 + i * 0.2)) * (1 - abs(k - 13) / 14)) for k in range(27)], fill=INK, width=2)
    f.T(248, y + 12, f"訊號名稱 {i + 1}", 28, "Bold")
    f.T(248, y + 52, "一段對訊號本身的描述（一行）", 24)
    f.T(248, y + 84, "取得地點・來源類型", 24, fill=(90, 90, 90))
    if i == 1: f.E(890, y + 16, 906, y + 32, fill=RED)
pager(f, 96, 924, "第 1 頁／2")
f.R(996, 204, 1824, 420, fill=CARD, outline=LINE, width=2)
f.L([(1016 + k * 6, 312 + 80 * math.sin(k * 0.45) * math.exp(-((k - 66) / 40) ** 2)) for k in range(132)], fill=INK, width=3)
f.T(1004, 212, "波形（靜態圖，不可點擊播放）", 24, fill=(110, 110, 110))
f.T(996, 444, "訊號名稱 1", 36, "Bold")
f.T(996, 500, "類型：人聲　取得：○○室・錄音檔", 24)
f.T(996, 544, "描述", 24, "Bold", fill=(90, 90, 90)); bars(f, 996, 580, [800, 780, 600])
f.T(996, 704, "聲證回想（已聽內容的筆記，主觀聽覺）", 24, "Bold", fill=(90, 90, 90)); bars(f, 996, 740, [760, 640])
f.R(996, 836, 1276, 892, fill=TABON, outline=LINE, width=2); f.T(1136, 864, "回想已聽內容", 26, anchor="mm")
f.T(1296, 864, "原件查聽需到現場通電設備", 24, fill=(110, 110, 110), anchor="lm")
hint(f, "E 回想　Esc 返回　Tab 關閉")
f.vdim(204, 420, 984, "216"); f.hdim(996, 1276, 904, "280", BLUE); f.vdim(204, 324, 940, "120", BLUE)
f.rulers([0, 64, 96, 248, 924, 996, 1276, 1824, 1920], [0, 64, 188, 204, 324, 420, 836, 892, 1016, 1080])
f.save("D_signals.png")

# ================= E 文件閱讀器 =================
f = base1920("E　文件閱讀器：左原圖、右轉錄", [
    "跨頁直接對照：左頁原件近景（可放大），右頁轉錄文字欄 760 px（規格 680–920），內文 28 px、行高 1.5、每行約 27 字。",
    "多頁文件顯示頁碼，不顯示「已讀 X／Y」。不確定資訊以「推測／無法證實／下落待確認」標籤寫明。閱讀時停表。"])
tabs(f, "觀察", dots=())
photo(f, 96, 140, 924, 936, "原件近景（保留現場構圖）", 28)
f.R(780, 152, 912, 196, fill=TABON, outline=LINE); f.T(846, 174, "＋ 放大", 24, anchor="mm")
f.R(96, 960, 300, 1016, outline=LINE, fill=TABON); f.T(198, 988, "［  上一張", 26, anchor="mm")
f.T(510, 988, "第 2 頁／3", 26, "Bold", anchor="mm")
f.R(720, 960, 924, 1016, outline=LINE, fill=TABON); f.T(822, 988, "下一張  ］", 26, anchor="mm")
f.T(1030, 140, "文件標題", 36, "Bold"); f.T(1030, 196, "來源：○○室・紙本　第 2 頁", 24, fill=(90, 90, 90))
y = 252
for i in range(15):
    w = 760 if i % 5 != 4 else 420
    if i == 7:
        f.R(1030, y - 4, 1120, y + 32, fill=(255, 255, 255), outline=RED, width=2); f.T(1075, y + 14, "推測", 22, "Bold", fill=RED, anchor="mm")
        f.R(1132, y + 6, 1790, y + 26, fill=(205, 200, 188))
    else:
        f.R(1030, y + 6, 1030 + w, y + 26, fill=(205, 200, 188))
    y += 42
f.T(1030, 902, "（轉錄超出時在本頁內垂直捲動，不縮字）", 24, fill=(120, 120, 120))
hint(f, "［ ］ 換頁　E 放大原件　Esc 返回筆記")
f.hdim(1030, 1790, 236, "轉錄欄 760"); f.vdim(252, 294, 1810, "42", BLUE); f.hdim(96, 924, 128, "原件 828 × 796")
f.rulers([0, 64, 96, 924, 1030, 1790, 1920], [0, 64, 140, 252, 936, 1016, 1080])
f.save("E_document.png")

# ================= F 人物板 =================
f = base1920("F　調查頁：人物板（關係線＋欄位改寫）", [
    "線型：實線＝文件或實物可驗證　雙線＝兩個獨立來源　點線＝記憶中未證實　斷線＝已推翻（留淡痕）　開放端點＝對象未知",
    "把左頁卡片拖到頭像或欄位上填入；被推翻的欄位以灰色手寫線劃掉，新文字寫在下方，舊字仍可辨識。未知者為「?」頭像。"])
tabs(f, "調查"); card_grid(f, "候選卡", focus=2); right_subtabs(f, "人物板")
nodes = {"A": (1100, 300), "B": (1400, 290), "C": (1700, 300), "D": (1250, 470), "E": (1580, 476)}
def ln(a, b, kind):
    (x0, y0), (x1, y1) = nodes[a], nodes[b]
    if kind == "solid": f.L([(x0, y0), (x1, y1)], fill=INK, width=3)
    elif kind == "double":
        f.L([(x0, y0 - 4), (x1, y1 - 4)], fill=INK, width=2); f.L([(x0, y0 + 4), (x1, y1 + 4)], fill=INK, width=2)
    elif kind == "dot":
        n = 18
        for k in range(n):
            if k % 2 == 0: f.L([(x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * k / n), (x0 + (x1 - x0) * (k + 1) / n, y0 + (y1 - y0) * (k + 1) / n)], fill=INK, width=3)
    elif kind == "broken":
        f.L([(x0, y0), (x0 + (x1 - x0) * .42, y0 + (y1 - y0) * .42)], fill=(170, 170, 170), width=3)
        f.L([(x0 + (x1 - x0) * .58, y0 + (y1 - y0) * .58), (x1, y1)], fill=(170, 170, 170), width=3)
ln("A", "B", "solid"); ln("B", "C", "double"); ln("A", "D", "dot"); ln("D", "E", "broken"); ln("B", "E", "solid")
f.L([(1700, 300), (1800, 410)], fill=INK, width=3); f.E(1792, 402, 1808, 418, outline=INK, width=3, fill=PAPER)
for k, (x, y) in nodes.items():
    sel = k == "D"
    if sel: f.R(x - 64, y - 74, x + 64, y + 84, outline=FOCUS, width=6)
    f.R(x - 56, y - 66, x + 56, y + 76, fill=CARD, outline=LINE, width=2)
    if k == "E": f.T(x, y - 4, "?", 56, "Bold", fill=(120, 120, 120), anchor="mm")
    else: photo(f, x - 46, y - 56, x + 46, y + 30, "", 1)
    f.T(x, y + 52, "?" if k == "E" else f"人物 {k}", 24, "Bold", anchor="mm")
f.R(996, 584, 1824, 948, fill=CARD, outline=LINE, width=2)
f.T(1016, 596, "人物 D", 36, "Bold"); f.T(1804, 618, "已填 3 欄", 24, fill=(110, 110, 110), anchor="rm")
rows = [("欄位一", "已填入的內容（來源卡）"), ("欄位二", "主角原本的敘述"), ("欄位三", "")]
y = 660
for i, (k, v) in enumerate(rows):
    f.T(1016, y, k, 26, "Bold", fill=(90, 90, 90))
    if i == 1:
        f.T(1160, y, v, 28, fill=(120, 120, 120)); f.L([(1156, y + 20), (1160 + f.tw(v, 28) + 6, y + 18)], fill=(130, 130, 130), width=3)
        f.T(1160, y + 44, "被證據改寫後的內容", 28, "Bold"); y += 96
    elif v:
        f.T(1160, y, v, 28); y += 64
    else:
        for xx in range(1160, 1780, 20): f.L([(xx, y + 34), (xx + 10, y + 34)], fill=LINE, width=2)
        f.T(1170, y, "拖入卡片填寫", 24, fill=(140, 140, 140)); y += 64
f.R(1624, 892, 1804, 936, fill=TABON, outline=LINE, width=2); f.T(1714, 914, "提交", 26, "Bold", anchor="mm")
hint(f, "E 拿起／放下　Esc 返回　Tab 關閉")
f.vdim(196, 560, 984, "關係圖 364"); f.vdim(584, 948, 1836, "欄位 364"); f.hdim(1044, 1156, 392, "112", BLUE)
f.rulers([0, 64, 96, 924, 996, 1160, 1824, 1920], [0, 64, 188, 196, 560, 584, 948, 1016, 1080])
f.save("F_people.png")

# ================= G 結論選擇 =================
f = base1920("G　時序軌：三格排妥後的結論選擇", [
    "三格都放好後，右頁上半的詳情區換成三個說法；選定一個再按提交。選錯顯示「來源不支持這個說法。」，可回查重選，不扣資源。",
    "說法順序固定，不標正解；鍵盤／手把逐條選取。R31 終軌不出現這一步。支軌＝兩格、終軌＝一格，格子置中、尺寸不變。"])
tabs(f, "調查"); card_grid(f, "候選卡", focus=0, locked=(1, 2, 3)); right_subtabs(f, "時序軌")
f.T(996, 212, "這三張卡說明了什麼？", 36, "Bold")
for i in range(3):
    y = 272 + i * 88
    sel = i == 1
    f.R(996, y, 1824, y + 80, fill=TABON if sel else CARD, outline=FOCUS if sel else LINE, width=6 if sel else 2)
    f.E(1016, y + 26, 1044, y + 54, outline=INK, width=3, fill=INK if sel else CARD)
    f.T(1064, y + 40, f"說法 {'一二三'[i]}：一句完整的推論（≤ 30 字）", 28, anchor="lm")
f.T(996, 548, "[系統] 來源不支持這個說法。", 26, fill=(110, 110, 110))
for i, n in enumerate(["起因", "過程", "對照"]):
    x = 996 + i * 284
    f.T(x + 130, 616, n, 28, "Bold", anchor="mm")
    f.R(x, 640, x + 260, 900, fill=CARD, outline=LINE, width=3)
    photo(f, x + 10, 650, x + 250, 800, "", 1); f.T(x + 16, 812, f"卡片短標題 {i + 1}", 26, "Bold")
f.R(1624, 912, 1824, 956, fill=TABON, outline=LINE, width=3); f.T(1724, 934, "提交", 26, "Bold", anchor="mm")
hint(f, "W／S 選說法　E 確認　Esc 返回")
f.vdim(272, 352, 984, "80"); f.hdim(996, 1824, 260, "說法列 828")
f.rulers([0, 64, 96, 924, 996, 1824, 1920], [0, 64, 188, 272, 352, 560, 640, 900, 956, 1016, 1080])
f.save("G_conclusion.png")

# ================= H 1280 × 720 單頁 =================
f = Frame("H　1280 × 720（或 UI 150%）：單頁模式", 1280, 720, safe=43, legend=[
    "字級等比例換算：卡片標題 19、次要資料 16（＝1920 的 28／24），不再另外縮小。左欄卡片清單垂直捲動；放置區維持可拖曳尺寸。",
    "詳情欄改為按 R（手把 RS 按下）開啟的覆層，從右側滑入、蓋住放置區；跨頁的左右兩頁合成一頁，紙張只留單頁。"])
s = 2 / 3
x = 64
for n in ["觀察", "路線", "調查", "訊號庫"]:
    on = n == "調查"
    f.R(x, 43, x + 120, 80, fill=TABON if on else TABOFF, outline=LINE, width=2 if on else 1)
    f.T(x + 60, 61, n, 19, "Bold" if on else "Regular", anchor="mm"); x += 128
x = 760
for n in ["時序軌", "人物板", "已鎖定"]:
    on = n == "時序軌"
    f.R(x, 43, x + 112, 80, fill=TABON if on else TABOFF, outline=LINE, width=2 if on else 1)
    f.T(x + 56, 61, n, 19, "Bold" if on else "Regular", anchor="mm"); x += 120
f.T(64, 96, "候選卡", 24, "Bold")
for i in range(3):
    y = 132 + i * 172
    card(f, 64, y, 300, 160, f"卡片短標題 {i + 1}", "來源房・可證明程度", sel=i == 0, s=s)
f.R(372, 132, 380, 640, fill=(210, 204, 190)); f.R(372, 132, 380, 300, fill=(150, 145, 135))
for i, n in enumerate(["起因", "過程", "對照"]):
    xx = 420 + i * 270
    f.T(xx + 125, 112, n, 19, "Bold", anchor="mm")
    f.R(xx, 132, xx + 250, 382, outline=LINE, width=3); f.T(xx + 125, 257, "空格", 19, fill=(140, 140, 140), anchor="mm")
f.R(420, 410, 1210, 600, fill=CARD, outline=LINE, width=2)
f.T(440, 424, "詳情覆層（R 開啟時從右滑入）", 19, "Bold", fill=(110, 110, 110))
bars(f, 440, 470, [700, 640, 500], h=14, gap=26)
f.R(1090, 620, 1210, 652, fill=TABON, outline=LINE, width=2); f.T(1150, 636, "提交", 19, "Bold", anchor="mm")
f.T(420, 664, "E 拿起／放下　R 詳情　Esc 返回　Tab 關閉", 18, anchor="lm")
f.hdim(64, 364, 646, "300", BLUE); f.vdim(132, 292, 52, "160", BLUE)
f.hdim(420, 670, 394, "250"); f.vdim(132, 382, 1222, "250")
f.rulers([0, 64, 364, 420, 1210, 1280], [0, 43, 80, 132, 382, 600, 677, 720])
f.save("H_1280_single.png")
print("done")
