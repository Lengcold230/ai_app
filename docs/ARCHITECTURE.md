# 日式求籤祈福系統 - 架構設計文件 (Architecture)

## 1. 系統概述 (System Overview)
- **架構目標 (Architecture Goals)**：建立一個輕量、高互動性且具備歷史紀錄功能的求籤系統。前端需確保動畫流暢 (60 FPS)，後端需提供快速可靠的 API，以便進行抽籤邏輯處理與存取使用者的抽籤紀錄。
- **系統邊界與上下文 (Context)**：系統分為使用者介面 (Frontend)、業務邏輯與資料存取層 (Backend)、以及本地資料庫 (SQLite)。系統自成一體，目前無需依賴外部第三方 API。

## 2. 核心技術棧 (Technology Stack)
- **前端 (Frontend)**：Vanilla HTML5, CSS3, JavaScript (純客戶端運行，不使用 React/Vue 等大型框架，確保載入速度極快並專注於 DOM 動畫控制)。
- **後端 (Backend)**：Python, FastAPI (輕量、高效能的非同步 API 框架)。
- **資料庫與儲存 (Database & Storage)**：SQLite (使用關聯式資料庫儲存使用者的抽籤紀錄)。
- **基礎設施 (Infrastructure)**：本地運行測試 (Localhost)，未來可容器化部署至雲端平台。

## 3. 目錄結構 (Directory Structure)
```text
ai_app/
├── backend/                  # 後端程式碼目錄
│   ├── main.py               # FastAPI 進入點
│   ├── models.py             # 資料庫模型與 Pydantic Schema 定義
│   ├── database.py           # SQLite 連線設定
│   ├── routers/              # API 路由 (如 /api/draw, /api/history)
│   └── requirements.txt      # 後端相依套件清單
├── frontend/                 # 前端程式碼目錄
│   ├── index.html            # 主頁面
│   ├── css/
│   │   └── style.css         # 樣式與動畫 (和風設計)
│   ├── js/
│   │   ├── main.js           # 頁面主邏輯 (投幣、搖籤流程)
│   │   └── api.js            # 與後端溝通的 API 封裝
│   └── assets/               # 圖片、音效等靜態資源
└── docs/                     # 文件目錄
    ├── PRD.md                # 產品需求文件
    └── ARCHITECTURE.md       # 架構設計文件 (本文件)
```
- **說明**：前後端代碼分離，便於日後維護。前端作為靜態檔案可由獨立的 Web Server 或 FastAPI 本身提供。

## 4. 系統架構圖與流程圖 (Architecture & Flow Diagrams)

### 系統架構圖 (System Architecture Diagram)
```mermaid
graph TD
    Client[Browser (HTML/CSS/Vanilla JS)] -->|REST API Request| Backend[FastAPI Backend]
    Backend -->|Read/Write| DB[(SQLite Database)]
```

### 資料流向圖 (Data Flow Diagram)
```mermaid
sequenceDiagram
    participant User
    participant Frontend
    participant Backend
    participant Database

    User->>Frontend: 投入 100 日圓
    Frontend->>Frontend: 解鎖籤筒狀態與動畫
    User->>Frontend: 搖動籤筒
    Frontend->>Frontend: 播放搖籤動畫
    Frontend->>Backend: POST /api/draw (請求抽籤)
    Backend->>Backend: 依機率隨機產生籤詩
    Backend->>Database: INSERT 紀錄至歷史資料表
    Database-->>Backend: 儲存成功
    Backend-->>Frontend: 回傳籤詩資料 (運勢、吉凶)
    Frontend->>User: 顯示籤詩結果
```

## 5. 模組設計與元件劃分 (Module & Component Design)
- **核心模組 (Core Modules)**：
  - **投幣與互動模組 (Coin & Interaction Module, Frontend)**：處理使用者的投幣拖曳/點擊事件，以及後續的搖籤動畫觸發。
  - **抽籤模組 (Draw Module, Backend)**：負責後端隨機抽取籤詩的核心邏輯 (依據 PRD 機率：大吉 15%、吉 20%、中吉 20%、小吉 15%、末吉 15%、凶 10%、大凶 5%)。
  - **歷史紀錄模組 (History Module, Backend & Frontend)**：後端提供 CRUD API 供前端讀取使用者歷史紀錄，前端則負責將資料渲染成列表形式。
- **共用元件 (Shared Components)**：
  - **API Client**：前端 `api.js`，統一處理對後端 FastAPI 的非同步請求與錯誤捕捉。

## 6. 狀態管理與資料結構 (State Management & Data Structures)
- **全局狀態 (Global State)**：
  - 前端主要透過原生變數管理應用狀態：`coinInserted` (布林值，標示是否已投幣)、`isDrawing` (布林值，標示是否正在抽籤中防抖)、`fortunesHistory` (陣列，快取歷史紀錄)。
- **核心資料模型 (Data Models)**：
  - **FortuneRecord (後端資料表 / API 結構)**
    - `id` (Integer, Primary Key)
    - `result` (String, 例如：大吉)
    - `poem` (String, 籤詩內容)
    - `details` (JSON/String, 包含戀愛、健康、事業等細項運勢)
    - `created_at` (Datetime, 抽籤時間)

## 7. 關鍵技術決策 (Architectural Decisions / ADRs)
- **採用 Vanilla JS 而非 React/Vue**：因為本專案是一個以視覺展示、微動畫為主且結構相對單純的單頁應用，不需要複雜的虛擬 DOM 或元件狀態同步。直接操作 DOM 與 CSS 結合可以發揮最直接的效能，並降低專案複雜度。
- **採用 FastAPI + SQLite**：FastAPI 具備極佳的效能、簡單的開發語法以及內建自動化 API 說明文件 (Swagger UI)，非常適合快速建立輕量級後端。SQLite 無需額外配置資料庫伺服器，對目前的資料規模與需求而言是最理想的儲存方案。
- **抽籤邏輯置於後端**：為確保機率公正性並避免前端代碼遭竄改，同時確保每一次的抽籤結果都能立刻同步寫入資料庫歷史紀錄，我們決定將抽籤隨機邏輯放在後端，前端只負責發送請求與呈現結果。

## 8. 安全性與效能考量 (Security & Performance)
- **安全性 (Security)**：
  - 基礎防禦：FastAPI 內建防護，且資料庫操作將透過 ORM (如 SQLAlchemy) 來防範 SQL Injection。
  - 使用者識別：雖然尚未實作完整的帳號登入系統，但可透過簡易的 Client ID 或是 LocalStorage 儲存 User Token，以便在歷史紀錄 API 呼叫中關聯特定使用者的資料。
- **效能 (Performance)**：
  - 前端：高度依賴 CSS 動畫 (`transform` 與 `opacity`) 以觸發 GPU 硬體加速，確保搖籤、硬幣掉落等動畫能流暢執行 (達到 60 FPS)。預加載靜態資源 (圖片) 以防動畫卡頓。
  - 後端：FastAPI 的非同步特性配合輕量 SQLite，確保每次抽籤或歷史紀錄的 API 響應時間遠低於 PRD 要求的 500ms 閾值。
