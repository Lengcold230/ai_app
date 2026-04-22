---
name: implement
description: "This skill provides guidelines for code generation and implementation tasks. It enforces the use of a specific tech stack: HTML for the frontend and FastAPI + SQLite for the backend, while adhering to standard implementation practices."

---

## Description
This skill provides the structure and guidelines for code generation and implementation tasks. It ensures that all generated code adheres to the chosen technology stack, directory structure, and best practices.

## Technology Stack
- **Frontend**: HTML (Vanilla HTML/CSS/JS)
- **Backend**: FastAPI (Python)
- **Database**: SQLite

## Instructions

When implementing features or generating code, follow these core guidelines:

### 1. 系統架構與專案結構 (Architecture & Structure)
- 確保前後端代碼有良好的組織與分離。
- 後端使用 FastAPI 提供 RESTful APIs 供前端呼叫。
- 預設資料庫為 SQLite，需妥善管理 `.db` 檔案的位置（例如放置於 `data/` 目錄或依專案結構規劃）。

### 2. 前端開發規範 (Frontend Guidelines - HTML)
- **核心技術**：優先使用純 HTML、Vanilla CSS 與 JavaScript，避免在未經要求時引入大型框架。
- **API 串接**：使用原生的 `fetch` API 與 FastAPI 後端進行非同步資料交換。
- **UI/UX 設計**：介面應具備現代感，使用響應式設計 (RWD)。可以適度運用 CSS 微動畫提升使用者體驗。
- **語意化標籤與 SEO**：使用 HTML5 語意化標籤（如 `<header>`, `<main>`, `<section>`, `<footer>`），並確保頁面包含正確的 `<title>` 與 `<meta>` 標籤。

### 3. 後端開發規範 (Backend Guidelines - FastAPI)
- **API 設計 (RESTful APIs)**：路由路徑應具備描述性，正確使用 HTTP Methods (GET, POST, PUT, DELETE)。
- **資料驗證 (Data Validation)**：一律使用 Pydantic Models 定義 Request 與 Response 的 Schema，確保資料格式正確。
- **依賴注入 (Dependency Injection)**：使用 FastAPI 的 `Depends` 來管理資料庫連線會話 (Session) 或驗證機制。
- **錯誤處理 (Error Handling)**：若發生錯誤或找不到資源，應拋出 `HTTPException` 並附帶適當的 HTTP 狀態碼與明確的錯誤訊息。

### 4. 資料庫規範 (Database Guidelines - SQLite)
- **連線與會話管理**：確保資料庫連線在 Request 結束後能安全關閉，避免 Locked 或 Memory Leak 問題。
- **操作方式**：可依需求選擇使用 ORM（如 SQLAlchemy）或原生 SQL 語法（如 `sqlite3`）。
- **初始化**：系統應提供資料庫初始化的機制或腳本，在首次啟動時自動建立所需之資料表。

### 5. 程式碼品質與執行方式 (Code Quality & Execution)
- **註解與可讀性**：關鍵邏輯應附上註解，變數與函式命名需具備意義 (Snake Case for Python, Camel/Pascal Case for JS)。
- **模組化**：當程式碼變大時，應將路由 (Routers)、資料庫模型 (Models)、與業務邏輯 (Services) 進行拆分。
- **執行指引**：在生成程式碼後，應告知使用者如何啟動服務（例如提供 `uvicorn main:app --reload` 的指令）。

## Notes
- 當修改現有專案時，請遵循既有的程式碼風格。
- 此文件為指引，若使用者有針對特定任務提出其他要求，應在不破壞核心架構的前提下配合調整。
