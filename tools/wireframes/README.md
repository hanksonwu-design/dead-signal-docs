# UI 功能線框產生腳本

這些腳本用 Pillow 畫出 07-03「線框定稿」的 1920×1080 與 1280×720 功能線框，輸出到 `assets/07_視聽與介面/assets/ui_wireframes/`。

```
python tools/wireframes/wire6.py <輸出資料夾>   # 01–32
python tools/wireframes/wire7.py <輸出資料夾>   # 33 之後（依序 exec wire8_pages … wire13_pages）
```

- 字型用 Noto Sans CJK TC（`NotoSansCJKtc-Regular.otf`／`-Bold.otf`）；預設讀 `%LOCALAPPDATA%/Microsoft/Windows/Fonts/`，可用環境變數 `WIRE_FONT_DIR` 指定其他資料夾。
- `wire7.py` 會先刪除輸出資料夾裡 33 號以後的 PNG 再重畫。
- 放進 repo 時檔名加上 `線框_` 前綴（圖像目錄以此略過，不另配圖號），並以 96 色索引色壓縮（Pillow `quantize`）。
- 改規格時先改正文，再改對應頁的腳本重畫；頁號不重排，刪除的頁留空號。
- `wire2.py` 另會輸出 `A_…`～`H_…` 等早期草稿，不放進 repo。
