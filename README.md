# ⚾ CPBL-Auto-Reporter: 中職全自動進階數據戰報系統

這是一個專為中華職棒（CPBL）球迷與數據分析者設計的自動化工具。透過 **Python Selenium** 爬取 **Rebas** 網站的即時數據，並利用 **Pandas** 進行清洗與排序，最後透過 **Matplotlib** 生成一張具有專業媒體質感的 PNG 數據圖卡。

---

## 🚀 核心功能
* **動態數據爬取**：自動處理 JavaScript 非同步載入網頁，抓取最新的進階與標準數據。
* **多源數據整合**：同步分析打擊（AVG, OBP, SLG, OPS, OPS+）與投手（ERA, WHIP, FIP, K%, ERA+）表現。
* **自動化個人獎項篩選**：實時找出聯盟目前的「安打王」、「全壘打王」、「勝投王」與「三振王」等八大獎項領先者。
* **專業圖卡生成**：自動生成深藍色調的數據戰報，方便在社群媒體或簡報中直接分享。

## 🛠️ 技術關鍵 (Tech Stack)
* **Language**: Python 3.13
* **Libraries**: 
    * `Selenium`: 模擬瀏覽器行為與動態內容處理。
    * `Pandas`: 處理 MultiIndex 雙層標題、數據清洗與欄位模糊搜尋。
    * `Matplotlib`: 高品質數據視覺化與圖卡排版。
    * `BeautifulSoup4`: 網頁 DOM 結構深度解析（備用）。

## 📈 解決過的技術挑戰
1.  **動態標題處理**：開發了自動偵測 MultiIndex (雙層標題) 的邏輯，並使用 `droplevel` 確保數據對齊。
2.  **欄位模糊比對**：針對不同年度或網頁版面變動導致的欄位名稱不一（如：H 與 安打），開發了關鍵字比對函式。
3.  **Matplotlib 佈局優化**：解決了表格與下方榮譽榜區塊疊加的問題，透過 `subplots_adjust` 實現精準的視覺比例調整。
4.  **中文字型配置**：成功解決 Python 繪圖常見的中文亂碼問題，完美渲染「微軟正黑體」。

## 📂 檔案結構
* `cpbl_scraper.py`: 主程式腳本。
* `CPBL_Batter_Report.png`: 自動生成的打擊數據圖卡。
* `CPBL_Pitcher_Report.png`: 自動生成的投手數據圖卡。

## ⚙️ 快速開始
1. **安裝環境**:
   ```bash
   pip install selenium pandas matplotlib beautifulsoup4 lxml html5lib
