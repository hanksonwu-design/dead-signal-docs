SHADOW = (175, 168, 152)
def tabs(f, names, on, x=96, y=96):
    for i, n in enumerate(names):
        w = f.tw(n, 26) + 48; o = i == on
        f.R(x, y, x + w, y + 54, fill=(60, 60, 64) if o else (30, 30, 34), outline=WH if o else WG, width=2)
        f.T(x + w / 2, y + 27, n, 26, "Bold" if o else "Regular", fill=WH, anchor="mm"); x += w + 12

def optrows(f, opts, focus, y0=180, x0=96, x1=1124, rh=80):
    for i, (n, v) in enumerate(opts):
        y = y0 + i * rh
        if n == focus: f.R(x0 - 6, y - 6, x1 + 6, y + rh - 10, outline=FOCUS, width=4)
        f.R(x0, y, x1, y + rh - 16, fill=(30, 30, 34), outline=WG)
        f.T(x0 + 28, y + (rh - 16) / 2, n, 26, fill=WH, anchor="lm")
        f.T(x1 - 150, y + (rh - 16) / 2, "‹　" + v + "　›", 24, "Bold" if n == focus else "Regular", fill=WH, anchor="mm")

STABS = ["視覺", "聲音與字幕", "操作與輔助", "按鍵", "內容提醒"]

# ===== 75 按住改為切換 =====
f = Frame("75　按住的三種形式：標準、切換式累積、再按一次確認", legend=[
    "設定「按住改切換」開啟後，簽核列左端多一個「切換」字樣，提示列改寫「按 E 開始・再按取消」。累積中可以放開手；再按一下＝取消並歸零，右鍵／Esc 也取消。",
    "權限反擊（2.5 秒、小花 4.0 秒）累積滿後停在「再按一次確認」，不會自動提交；確認前仍可取消。訊號施放與一般不可逆操作（0.6／1.2 秒）改成「選取 → 再按一次確認」。",
    "三種形式寫入的結果完全相同，不影響成就、結局或證據。累積中進入暫停、失焦或控制器中斷時歸零，不保留半條。"])
scene(f, 0.35)
cols = [("標準（按住）", [("按住 E　核可", 0.55, None), ("放開＝取消", None, None)]),
        ("切換式累積", [("〔切換〕按 E 開始　核可", 0.55, None), ("累積滿 → 再按一次確認", 1.0, None)]),
        ("再按一次確認", [("已選：訊號名稱 2", None, "sel"), ("再按 E　播放", None, "confirm")])]
for i, (t, rows) in enumerate(cols):
    x0 = 96 + i * 584; x1 = x0 + 552
    f.R(x0, 140, x1, 800, fill=(20, 20, 22), outline=WH, width=2)
    f.T(x0 + 28, 186, t, 28, "Bold", fill=WH, anchor="lm")
    for j, (txt, p, kind) in enumerate(rows):
        y = 300 + j * 200
        if p is not None: hold_bar(f, x0 + 28, y, x1 - x0 - 56, txt, p)
        elif kind == "sel":
            f.R(x0 + 22, y - 6, x1 - 22, y + 56, outline=FOCUS, width=4); f.R(x0 + 28, y, x1 - 28, y + 50, fill=(40, 40, 44), outline=WH, width=2)
            f.T(x0 + 48, y + 25, txt, 24, fill=WH, anchor="lm")
        elif kind == "confirm":
            f.R(x0 + 28, y, x1 - 28, y + 50, fill=(60, 60, 64), outline=WH, width=2); f.T((x0 + x1) / 2, y + 25, txt, 24, "Bold", fill=WH, anchor="mm")
        else:
            f.T(x0 + 28, y + 22, txt, 24, fill=WG, anchor="lm")
for i, t in enumerate(["凝神 0.8 秒・訊號辨識 1.5 秒", "權限反擊 2.5 秒・小花 4.0 秒", "訊號施放 0.6 秒・不可逆 1.2 秒"]):
    note(f, 124 + i * 584, 640, "適用：", 20); note(f, 124 + i * 584, 676, t, 20, WH)
note(f, 124 + 584, 720, "權限類滿格後一律再確認一次", 20)
hintbar(f, [("E／A／左鍵", "開始・再按取消"), ("右鍵／Esc／B", "取消")])
f.rulers([0, 96, 648, 1232, 1824, 1920], [0, 140, 300, 500, 800, 1080])
f.save("75_hold_toggle.png")

# ===== 76 存檔 =====
f = Frame("76　儲存進度：選槽、覆寫確認、延後保存", legend=[
    "暫停 →「儲存進度」：三個主存檔槽，焦點預設在目前流程的槽（標「目前流程」），存進自己的槽不另確認。存到另一個有內容的槽，才跳覆寫確認，焦點在「取消」。",
    "不穩定狀態（敵人移動、按住未完成、轉場等）按儲存：不寫檔，只顯示「〔系統〕將於狀態穩定後保存。」，到下一個安全狀態自動完成並出存檔圖示。",
    "槽位摘要沿用讀檔格式（幕｜房間、遊玩時間、寫入時間、手動／自動），不顯示結局傾向、抹除次數或證據百分比。新遊戲覆寫有內容的槽，用同一個確認框。"])
scene(f, 0.3)
f.R(96, 120, 1000, 900, fill=(20, 20, 22), outline=WH, width=2)
f.T(124, 170, "儲存進度", 30, "Bold", fill=WH, anchor="lm")
for i, (a, b, tag) in enumerate([("第三幕｜R18 舊配電間", "02:10:44　2026-12-02 22:05", "目前流程"),
                                 ("第一幕｜R3 宿舍走廊", "00:41:02　2026-11-20 20:11", ""), ("空槽", "", "")]):
    y = 220 + i * 210
    if i == 1: f.R(118, y - 6, 978, y + 186, outline=FOCUS, width=4)
    f.R(124, y, 972, y + 180, fill=(40, 40, 44), outline=WH, width=2)
    f.T(148, y + 40, f"槽 {i + 1}　" + a, 26, "Bold" if b else "Regular", fill=WH if b else WG, anchor="lm")
    if b: f.T(148, y + 90, b, 22, fill=WH, anchor="lm"); f.T(148, y + 136, "手動保存", 20, fill=WG, anchor="lm")
    if tag: f.R(800, y + 20, 950, y + 60, outline=WH); f.T(875, y + 40, tag, 20, fill=WH, anchor="mm")
f.R(1040, 240, 1824, 600, fill=(20, 20, 22), outline=WH, width=2)
f.T(1068, 290, "覆寫槽 2？", 30, "Bold", fill=WH, anchor="lm")
f.T(1068, 350, "第一幕｜R3 宿舍走廊（00:41:02）會被取代。", 24, fill=WH, anchor="lm")
f.T(1068, 394, "這個流程的自動存檔也會一起取代。", 22, fill=WG, anchor="lm")
btn(f, 1068, 480, 1420, 556, "取消", True); btn(f, 1450, 480, 1796, 556, "覆寫")
f.R(1040, 680, 1824, 780, fill=(0, 0, 0), outline=WG)
f.T(1432, 730, "〔系統〕將於狀態穩定後保存。", 26, fill=WH, anchor="mm")
note(f, 1040, 810, "不穩定狀態時的樣子：不開選槽頁，只出這一行（約 3 秒）", 20)
hintbar(f, [("↑↓／左搖桿", "選槽"), ("E／A／左鍵", "存入"), ("Esc／B／右鍵", "返回暫停")])
f.rulers([0, 96, 1000, 1824, 1920], [0, 120, 240, 600, 680, 900, 1080])
f.save("76_save_slots.png")

# ===== 77 照片 =====
f = Frame("77　筆記本封底的照片（F／十字下）", legend=[
    "R7 之前：照片綁在封底，按 F 出灰字「封底的布結還綁著」，不開頁。R7 之後按 F 直接翻到封底照片；筆記本裡也可翻到同一頁。翻看不改清晰度，沒有恐慌或安定作用。",
    "清晰度只隨劇情時刻變（過曝 → 輪廓可辨 → 五官逐漸清楚 → 完整清晰；R19–R21 破例三後暫時對不上焦），頁面不顯示階段名稱或進度。",
    "E／A 翻到背面（背面手寫一行），再按翻回。自動翻頁停約 3 秒，可按住略過。Esc／B 關閉，回到按 F 之前的畫面。"])
f.R(0, 0, 1919, 1079, fill=(40, 42, 46))
f.R(360, 120, 1560, 900, fill=PAPER, outline=LINE, width=2)
f.L([(960, 120), (960, 900)], fill=SHADOW, width=4)
f.T(400, 170, "封底", 24, "Bold", fill=INK, anchor="lm")
for i, (st, lab) in enumerate([(0.95, "過曝"), (0.6, "輪廓可辨"), (0.25, "完整清晰")]):
    x0 = 420 + i * 175; y0 = 260
    f.R(x0, y0, x0 + 150, y0 + 200, fill=(250, 248, 240) if i == 0 else (215, 210, 198), outline=INK)
    c = (int(60 + 180 * st),) * 3
    f.E(x0 + 45, y0 + 45, x0 + 105, y0 + 115, outline=c, width=2)
    f.R(x0 + 30, y0 + 125, x0 + 120, y0 + 195, outline=c, width=2)
    if i == 2:
        f.E(x0 + 60, y0 + 70, x0 + 66, y0 + 76, fill=INK); f.E(x0 + 84, y0 + 70, x0 + 90, y0 + 76, fill=INK)
        f.L([(x0 + 64, y0 + 96), (x0 + 75, y0 + 101), (x0 + 86, y0 + 96)], fill=INK, width=2)
    f.E(x0 + 40, y0 + 8, x0 + 48, y0 + 16, fill=INK); f.E(x0 + 102, y0 + 8, x0 + 110, y0 + 16, fill=INK)
    f.T(x0 + 75, y0 + 230, lab, 20, fill=INK, anchor="mm")
note(f, 420, 540, "（三個階段並排只為對照；畫面上一次只有一張）", 20, GREY)
note(f, 420, 580, "上緣兩個釘孔一直看得到", 20, GREY)
f.T(1000, 170, "背面", 24, "Bold", fill=INK, anchor="lm")
f.R(1060, 260, 1420, 740, fill=(245, 240, 228), outline=INK)
f.T(1240, 500, "〈手寫一行〉", 24, fill=INK, anchor="mm")
note(f, 1000, 800, "第一次翻到背面才寫入「看過背面」（R29 並排用）", 20, GREY)
hintbar(f, [("E／A／左鍵", "翻面"), ("按住 E", "略過自動翻頁"), ("Esc／B／右鍵", "關閉")])
f.rulers([0, 360, 960, 1560, 1920], [0, 120, 260, 740, 900, 1080])
f.save("77_photo.png")

# ===== 78 聲音收藏 =====
f = Frame("78　主選單「聲音收藏」", legend=[
    "完成 R9 支線（SQ-S）保存演唱後，主選單「讀取進度」下出現「聲音收藏」。只列已解鎖的項目，不留空格、不寫總數或收集率。",
    "選一項按 E 播放／停止；歌詞與錄音內容以文字同步顯示（字級跟字幕設定）。播放中不做波形動畫以外的演出，沒有循環或隨機播放。",
    "只在主選單與結算選單開放；遊戲中的暫停頁沒有入口。播放不改任何存檔或旗標。"])
f.R(0, 0, 1919, 1079, fill=(24, 24, 26))
f.T(96, 110, "聲音收藏", 34, "Bold", fill=WH, anchor="lm")
f.R(96, 160, 760, 900, fill=(20, 20, 22), outline=WH, width=2)
for i, (n, src) in enumerate([("〈SQ-S 歌名〉", "R9 點歌機・完整演唱")]):
    y = 190 + i * 130
    f.R(118, y - 6, 738, y + 116, outline=FOCUS, width=4)
    f.R(124, y, 732, y + 110, fill=(40, 40, 44), outline=WH, width=2)
    f.T(148, y + 38, n, 26, "Bold", fill=WH, anchor="lm"); f.T(148, y + 78, src, 22, fill=WG, anchor="lm")
note(f, 124, 360, "只列已解鎖項目；不留空格", 20)
f.R(800, 160, 1824, 900, fill=(20, 20, 22), outline=WH, width=2)
f.T(832, 210, "〈SQ-S 歌名〉", 30, "Bold", fill=WH, anchor="lm")
f.T(832, 256, "來源：R9 點歌機　長度約 0:50", 22, fill=WG, anchor="lm")
f.L([(832 + k * 15, 400 + (18 if k % 2 else -18) * (1 if k % 4 else 2)) for k in range(64)], fill=WH, width=2)
f.L([(832, 470), (1792, 470)], fill=(70, 70, 70), width=4); f.L([(832, 470), (1150, 470)], fill=WH, width=4)
f.T(832, 500, "0:17", 20, fill=WG, anchor="lm"); f.T(1792, 500, "0:50", 20, fill=WG, anchor="rm")
f.R(832, 580, 1792, 700, fill=(0, 0, 0))
f.T(1312, 620, "〈歌詞第一行〉", 28, fill=WH, anchor="mm"); f.T(1312, 664, "〈歌詞第二行〉", 28, fill=WG, anchor="mm")
btn(f, 832, 760, 1180, 836, "停止", True)
hintbar(f, [("↑↓", "選項目"), ("E／A／左鍵", "播放・停止"), ("Esc／B／右鍵", "回主選單")])
f.rulers([0, 96, 760, 800, 1824, 1920], [0, 160, 470, 580, 700, 900, 1080])
f.save("78_sound_collection.png")

# ===== 79 16:10 與 21:9 =====
f = Frame("79　16:10 與 21:9：中央 16:9 安全區", legend=[
    "線索熱點、剪影、字幕、提示列與所有面板一律在中央 16:9 內（藍框）。16:10 多出的上下只延伸背景與面板留白；21:9 兩側用環境延伸、模糊暗面或純黑。",
    "超寬不得提前看到 16:9 外的敵人、出口或線索；遊魂接近干擾從 16:9 的邊緣滲入，不畫在延伸區。文件閱讀欄維持 680–920 px，不鋪滿。",
    "設定「視覺」可校正安全區 90／95／100%：UI 依比例內縮，關鍵 UI 距 16:9 邊緣至少 64 px。"])
f.R(0, 0, 1919, 1079, fill=(40, 42, 46))
def ratio(x0, y0, w, h, cw, ch, lab, side):
    f.R(x0, y0, x0 + w, y0 + h, fill=(28, 28, 30), outline=WG, width=2)
    cx0 = x0 + (w - cw) / 2; cy0 = y0 + (h - ch) / 2
    f.R(cx0, cy0, cx0 + cw, cy0 + ch, fill=SCENE, outline=BLUE, width=3)
    f.R(cx0 + cw * 0.1, cy0 + ch * 0.25, cx0 + cw * 0.28, cy0 + ch * 0.85, fill=SC3)
    f.R(cx0 + cw * 0.25, cy0 + ch * 0.8, cx0 + cw * 0.75, cy0 + ch * 0.9, fill=(0, 0, 0)); f.T(cx0 + cw / 2, cy0 + ch * 0.85, "字幕", 18, fill=WH, anchor="mm")
    f.T(x0, y0 - 24, lab, 24, "Bold", fill=WH, anchor="lm")
    f.T(cx0 + 10, cy0 + 20, "16:9", 18, "Bold", fill=BLUE, anchor="lm")
    if side == "v":
        f.T(x0 + w / 2, y0 + (h - ch) / 4, "背景延伸", 18, fill=WG, anchor="mm"); f.T(x0 + w / 2, y0 + h - (h - ch) / 4, "背景延伸", 18, fill=WG, anchor="mm")
    else:
        f.T(x0 + (w - cw) / 4, y0 + h / 2, "延伸／暗面", 18, fill=WG, anchor="mm"); f.T(x0 + w - (w - cw) / 4, y0 + h / 2, "延伸／暗面", 18, fill=WG, anchor="mm")
ratio(96, 180, 720, 450, 720, 405, "16:10", "v")
ratio(900, 225, 924, 396, 704, 396, "21:9", "h")
f.R(96, 720, 1824, 940, fill=(20, 20, 22), outline=WG)
f.T(124, 760, "安全區校正（設定「視覺」）", 24, "Bold", fill=WH, anchor="lm")
for i, (t, pct) in enumerate([("100%", 1.0), ("95%", 0.95), ("90%", 0.9)]):
    x0 = 124 + i * 330; w = 196; h = 110
    f.R(x0, 790, x0 + w, 790 + h, outline=WG)
    iw, ih = w * pct, h * pct
    f.R(x0 + (w - iw) / 2, 790 + (h - ih) / 2, x0 + (w + iw) / 2, 790 + (h + ih) / 2, outline=WH, width=2 if i else 3)
    f.T(x0 + w + 16, 845, t, 22, fill=WH, anchor="lm")
note(f, 1080, 800, "白框四角對齊螢幕邊即可；", 22, WH)
note(f, 1080, 840, "校正只移 UI，不移場景構圖。", 22, WH)
f.rulers([0, 96, 816, 900, 1824, 1920], [0, 180, 630, 720, 940, 1080])
f.save("79_aspect_ratios.png")

# ===== 80 設定：聲音與字幕 =====
f = Frame("80　設定：聲音與字幕", legend=[
    "依 12.3：分軌音量（主、環境、對白／錄音、UI、低頻／心跳）、單聲道、動態範圍、耳鳴音量、聲音字幕。改值立即套用；音量項按住 ←→ 連續調整。",
    "選到聲音項時，右側試聽鈕播一段對應的樣本（環境＝滴水、對白＝一句錄音）；選到字幕項時右側顯示字幕預覽。",
    "方向字幕一律寫「左側／右側／門外／樓上」文字，不只放箭頭；單聲道時方向只靠字幕與畫面。"])
scene(f, 0.3)
tabs(f, STABS, 1)
optrows(f, [("主音量", "80"), ("環境", "100"), ("對白／錄音", "100"), ("UI", "70"), ("低頻／心跳", "60"),
            ("單聲道", "關"), ("動態範圍", "中"), ("耳鳴音量", "50"), ("聲音字幕", "必要＋環境聲")], "聲音字幕")
f.R(1160, 180, 1824, 700, fill=SCENE, outline=WH, width=2)
f.T(1180, 210, "預覽：聲音字幕", 22, "Bold", fill=WH, anchor="lm")
f.R(1220, 520, 1764, 620, fill=(0, 0, 0))
f.T(1492, 550, "〔左側：水管滴答〕", 26, fill=WH, anchor="mm"); f.T(1492, 594, "〈對白字幕〉", 26, fill=WH, anchor="mm")
note(f, 1160, 740, "必要＝只標劇情必要聲音；必要＋環境聲＝全部", 20)
btn(f, 1160, 790, 1480, 856, "試聽")
hintbar(f, [("↑↓／左搖桿", "選項"), ("←→", "改值"), ("Space／X", "試聽"), ("LB／RB", "分頁"), ("Esc／B", "返回")])
f.rulers([0, 96, 1124, 1824, 1920], [0, 96, 180, 700, 900, 1080])
f.save("80_settings_audio.png")

# ===== 44 設定：操作與輔助 =====
f = Frame("44　設定：操作與輔助", legend=[
    "依 12.4：按住改切換、停用拖曳、反應窗、限時操作、屏息輔助、遊蕩怨靈、提示等待、高壓片段摘要。選到哪一項，右側就用一句話寫它改了什麼、不改什麼。",
    "遊戲中途改值立即生效；正在進行的遭遇從下一拍起套用，不重置進度。所有輔助不關閉成就，片尾也不標記。",
    "「按住改切換」的樣子見 75；「遊蕩怨靈：僅前兆」時永遠不會被抓，前兆與接近干擾照常出現。"])
scene(f, 0.3)
tabs(f, STABS, 2)
optrows(f, [("按住改切換", "開"), ("停用拖曳", "關"), ("反應窗", "1.5×"), ("限時操作", "延長"), ("屏息輔助", "關"),
            ("遊蕩怨靈", "寬鬆"), ("提示等待", "180 秒"), ("高壓片段摘要", "關")], "遊蕩怨靈")
f.R(1160, 180, 1824, 640, fill=(20, 20, 22), outline=WH, width=2)
f.T(1188, 226, "遊蕩怨靈：寬鬆", 26, "Bold", fill=WH, anchor="lm")
for i, t in enumerate(["遊魂移動慢 25%；", "被抓只加恐慌（細節見 UA 契約）。", "", "不改：證據、結局、成就。", "前兆與接近干擾照常出現。"]):
    f.T(1188, 290 + i * 46, t, 24, fill=WH if i < 2 else WG, anchor="lm")
f.R(96, 840, 1124, 900, fill=(0, 0, 0)); f.T(610, 870, "所有輔助都不關閉成就，片尾也不標記。", 22, fill=WG, anchor="mm")
hintbar(f, [("↑↓／左搖桿", "選項"), ("←→", "改值"), ("LB／RB", "分頁"), ("Esc／B", "返回")])
f.rulers([0, 96, 1124, 1824, 1920], [0, 96, 180, 640, 840, 1080])
f.save("44_settings.png")

# ===== 82 抽查監控：在席確認（R11 服務測試） =====
f = Frame("82　抽查監控：在席確認（R11 服務測試）", legend=[
    "K1-01 選「本機服務測試」後回報「產線在席未清」，頁面下半展開四格抽查監控。收起本頁＝回到同一全景，可拿四格和眼前隔間逐一對照；不限時、沒有攻擊。",
    "選一格 → 標記「畫面未更新」→ 確認。C3 是循環的舊錄影（燈位、人數與現場相反；時間戳 03:41:18 跳回 03:41:07）。標錯只回「該鏡頭畫面持續更新，不能排除。」，不受罰、可改選。",
    "紅外黑白、廣角變形、低影格率都是鏡頭本身，不算異常。標記只寫進服務測試回報：不轉鏡頭、不錄影、不調閱或挑選任何人的影像；標記後 C3 轉灰底「訊號排除」。"])
term_frame(f, "R11 第三排終端　／　本機服務測試（K1-01）", dev=("供電 正常", "AX-17 已結束", "索引 K1-01"))
f.R(200, 214, 1720, 262, fill=(40, 26, 26), outline=TTXT); f.T(224, 238, "產線在席未清：C3 第三排 · 1　　　在席清空後方可測試服務門", 24, "Bold", fill=TTXT, anchor="lm")

def cctv(x0, y0, name, ts, mode, focus=False):
    x1, y1 = x0 + 520, y0 + 290
    if focus: f.R(x0 - 6, y0 - 6, x1 + 6, y1 + 6, outline=FOCUS, width=4)
    bg = (34, 34, 34) if mode in ("ir", "c4") else (22, 30, 38)
    f.R(x0, y0, x1, y1, fill=bg, outline=TLINE, width=2)
    if mode == "c4":   # 走道與 S-03 門
        f.P([(x0 + 60, y1 - 20), (x0 + 220, y0 + 70), (x0 + 300, y0 + 70), (x1 - 60, y1 - 20)], outline=(120, 120, 120), width=2)
        f.R(x0 + 230, y0 + 90, x0 + 290, y0 + 190, outline=(170, 170, 170), width=2); f.T(x0 + 260, y0 + 210, "S-03", 18, fill=(170, 170, 170), anchor="mm")
    else:              # 一排隔間（ir 時線條被廣角拉彎）
        for k in range(5):
            cx = x0 + 60 + k * 96; bend = 10 if mode == "ir" and k in (0, 4) else 0
            lit = mode == "c3"
            f.R(cx, y0 + 120 + bend, cx + 72, y0 + 170 + bend, fill=(200, 210, 190) if lit else (50, 50, 50), outline=(130, 130, 130))
            f.L([(cx - 8, y0 + 100), (cx - 8 - bend, y1 - 30)], fill=(110, 110, 110), width=2)
        if mode == "c3":  # 靠牆座位上的背影（臉埋在背光裡）
            sx = x0 + 60 + 4 * 96 + 36
            f.E(sx - 22, y0 + 160, sx + 22, y0 + 204, fill=(150, 150, 150)); f.P([(sx - 40, y1 - 30), (sx - 26, y0 + 204), (sx + 26, y0 + 204), (sx + 40, y1 - 30)], fill=(150, 150, 150))
            f.L([(x0, y0 + 150), (x1, y0 + 150)], fill=(230, 230, 230), width=2)   # 撕裂線
    f.R(x0, y0, x0 + 190, y0 + 36, fill=(0, 0, 0)); f.T(x0 + 12, y0 + 18, name, 20, "Bold", fill=WH, anchor="lm")
    f.R(x1 - 170, y0, x1, y0 + 36, fill=(0, 0, 0)); f.T(x1 - 12, y0 + 18, ts, 20, fill=WH, anchor="rm")

cctv(200, 290, "C1 第一排", "04:12:33", "ir")
cctv(740, 290, "C2 第二排", "04:12:33", "ir")
cctv(200, 610, "C3 第三排", "03:41:18 跳回", "c3", focus=True)
cctv(740, 610, "C4 走道・S-03", "04:12:33", "c4")
f.T(200, 920, "C3 時間戳 03:41:07 → 03:41:18 後跳回，閃一道橫向撕裂線（低動態：時間戳旁靜態「跳回」）", 20, fill=TDIM, anchor="lm")

f.R(1300, 290, 1720, 560, fill=(24, 36, 48), outline=TLINE)
f.T(1324, 324, "已選：C3 第三排", 26, "Bold", fill=TTXT, anchor="lm")
for i, t in enumerate(["收起本頁＝回到全景對照", "現場：只有 AX-17 一台亮", "現場：靠牆椅上沒有人"]):
    f.T(1324, 380 + i * 44, t, 22, fill=TTXT if i else TDIM, anchor="lm")
f.R(1300, 590, 1720, 660, fill=(36, 52, 66), outline=TTXT, width=2); f.T(1510, 625, "標記「畫面未更新」", 24, "Bold", fill=TTXT, anchor="mm")
f.T(1300, 700, "標錯（C1／C2／C4）：", 20, fill=TDIM, anchor="lm")
f.T(1300, 732, "「該鏡頭畫面持續更新，不能排除。」", 20, fill=TTXT, anchor="lm")
f.T(1300, 784, "標對：", 20, fill=TDIM, anchor="lm")
f.T(1300, 816, "「C3 畫面未更新，已排除在席判定。", 20, fill=TTXT, anchor="lm")
f.T(1300, 846, "　在席已清。」→ C3 灰底「訊號排除」", 20, fill=TTXT, anchor="lm")
hintbar(f, [("方向鍵／左搖桿", "選格"), ("E／A／左鍵", "標記・確認"), ("Esc／B／右鍵", "收起對照")])
f.rulers([0, 200, 740, 1300, 1760, 1920], [0, 100, 214, 290, 610, 900, 1080])
f.save("82_cctv_presence.png")
