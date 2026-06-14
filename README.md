CWA OpenData 天氣可視化網站

本專案為一個使用 Flask 建立的氣象資料可視化網站，透過中央氣象署（CWA）OpenData API 取得即時資料，並以網頁方式呈現。

*因為想要一個網頁看完我想要的資訊，所以做這個網頁，三年前做的，看起來有些兩光。

---
 Update 2026/06/14
 
 透過 AI 對 可視化UI (前端) 進行優化 完全透過 AI 更改前端 html, css, js 成果不錯 很符合現在vibe coding的風格

---

【功能】

* 顯示最新地震資訊
* 顯示高溫 / 低溫特報
* 顯示豪大雨特報
* 顯示 24 小時天氣預報
* 支援即時更新資料

---

【系統架構】

前端：

* HTML / CSS / JavaScript
* 動態呼叫 API 並更新畫面

後端：

* Flask
* 提供 API 並處理資料

---


【執行方式】

1. 安裝套件：

pip install flask requests xmltodict

2. 執行程式：

python app.py

3. 開啟瀏覽器：

http://localhost:5269

---

【API 路徑】

/api/earthquake   地震資料
/api/temp         溫度特報
/api/rain         降雨特報
/api/weather      天氣預報

---

【資料來源】

中央氣象署（CWA）OpenData
https://opendata.cwa.gov.tw/

---

本系統將 OpenData 轉換為網頁可視化內容，提供即時氣象資訊展示。
