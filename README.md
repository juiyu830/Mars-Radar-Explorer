---
title: Mars Radar Explorer
emoji: 🪐
colorFrom: red
colorTo: gray
sdk: docker
app_port: 7860
pinned: false
---

# Mars Radar Explorer V5.0-R2｜完整獨立版

## 使用方式（Spyder / Windows）
1. 停止舊版 Spyder 程式，關閉舊網站分頁。
2. 將新 ZIP 完整解壓縮。不要與舊版資料夾合併，也不要覆蓋舊檔。
3. 在 Spyder 用 File > Open 開啟新資料夾 Mars_Radar_Explorer_R2/main.py，按 F5。
4. Console 顯示 V5.0-R2、35244 products / 8811 orbits 及新網址。通常是 http://127.0.0.1:8766/；若已被佔用，使用 Console 印出的實際網址。
5. 瀏覽器會自動開啟，頁首應顯示 V5.0-R2｜完整獨立版。使用期間不要停止 Python。
6. 選地名或點地圖，再點選結果列表中的軌道編號。可選 Wind、No-wind、Clutter 或三圖比較。
7. 按「重設搜尋」清除舊影像、軌道、年份及搜尋條件，恢復預設地區與全球視圖，不需要重啟 Python。

也可以雙擊 START_WINDOWS.bat。只需 Python 3.10 以上，無需 pip 安裝。

## 本版內容
- 原 V5.0 地圖與手動選取軌道方式。
- 重設搜尋、新查詢清除舊圖、避免晚到的舊請求覆蓋畫面。
- 已移除地下反射深度估算及其計算程式。
- 預設使用新連接埠 8766、禁止瀏覽器使用過期網頁快取。
- 原始 ODE TXT、JSON、SQLite、完整 Python 模組、網站及研究案例均附上。
- 只需執行 main.py，會自動產生 index.html。

## 資料與限制
35,244 筆官方產品，8,811 條軌道。地圖為經緯度索引，點位為觀測中心而非完整測線。地名為概略中心。雷達 PNG 首次下載需要連網，並依官方目錄與檔名查找；若失敗，使用產品頁面及官方檔案連結，不顯示替代假圖。官方研究案例與目前選擇的軌道獨立。完整測線及真實地形底圖尚未整合。

## 檔案
- main.py：唯一執行入口
- modules/catalog.py：整理官方索引
- modules/archive.py：查找及快取官方 PNG
- modules/site.py：生成網站
- data/catalog.txt：原始官方索引
- data/orbits.json、orbits.sqlite：資料庫
- website/template.html、index.html、cases.html：網站及案例


## Hugging Face Spaces
建立 Docker Space，將本資料夾內所有檔案上傳至 Space 根目錄。等待 Build 完成。雲端快取可能在重啟後消失。
