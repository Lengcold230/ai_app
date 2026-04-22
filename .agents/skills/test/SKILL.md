---
name: test
description: "This skill provides guidelines and best practices for writing and executing tests within the project. It focuses on testing the FastAPI + SQLite backend using pytest, and provides strategies for testing the vanilla HTML/JS frontend."

---

## Description
This skill provides the structure and guidelines for writing and maintaining tests. It ensures the application is robust and functions as expected by covering both backend APIs and frontend interactions.

## Technology Stack for Testing
- **Backend**: `pytest`, `pytest-asyncio`, `httpx` (for FastAPI TestClient)
- **Database**: SQLite (推薦使用 In-memory `:memory:` 進行測試)
- **Frontend**: Vanilla JS testing (例如使用 `Jest` 測試邏輯) / 端到端測試 (例如使用 `Playwright` 測試整體 UI)

## Instructions

When generating or updating tests, adhere to the following guidelines:

### 1. 測試專案結構 (Test Directory Structure)
- 將所有測試放置於專案根目錄的 `tests/` 資料夾下。
- 依照前後端分離的原則，可再細分為 `tests/backend/` 與 `tests/frontend/`。
- Python 測試檔案的命名應以 `test_` 開頭（例如 `test_main.py`, `test_users.py`），以利 `pytest` 自動探索。

### 2. 後端測試規範 (Backend Testing - FastAPI & SQLite)
- **測試運行器**：一律使用 `pytest` 執行後端測試。
- **API 測試 (TestClient)**：使用 FastAPI 提供的 `TestClient` 發送 HTTP 請求並驗證 Response 的狀態碼與 JSON 內容。
- **資料庫隔離 (Database Isolation)**：
  - 在測試環境中，請覆蓋 (Override) `get_db` 之類的資料庫 Dependency。
  - 使用獨立的測試用 SQLite 資料庫（強烈建議使用記憶體資料庫 `sqlite:///:memory:`）來確保測試執行速度與隔離性。
  - 利用 pytest 的 `fixture` (搭配 `yield`) 在每個測試前後建立與清理資料表，確保每個測試案例都在乾淨的狀態下執行。
- **斷言驗證 (Assertions)**：
  - 驗證正確的 HTTP 狀態碼（如 200, 201）。
  - 驗證錯誤處理的狀態碼（如 400, 404, 422）及錯誤訊息。
  - 驗證資料庫中的資料是否如預期被新增、修改或刪除。

### 3. 前端測試規範 (Frontend Testing - HTML/JS)
- **邏輯測試**：針對純 JavaScript 函式（如數學運算、字串處理），可以獨立撰寫單元測試。
- **DOM 測試與 Mocking**：若需測試畫面互動，需提供 DOM 模擬環境（如 jsdom）。對於呼叫後端的 `fetch` 請求，應進行 Mocking（攔截並回傳假資料），避免前端測試依賴後端的真實運行。

### 4. 測試撰寫原則 (Testing Best Practices)
- **AAA 模式**：遵循 Arrange (準備資料與環境), Act (觸發行為/發送請求), Assert (驗證結果與狀態) 的結構。
- **獨立性 (Independence)**：每個測試案例必須完全獨立，不可依賴其他測試的執行結果或順序。
- **邊界條件 (Edge Cases)**：除了一般正常流程 (Happy Path) 外，務必包含異常輸入、空資料、無效權限等邊界條件的測試。

## Notes
- 執行測試的預設指令為：`pytest` 或 `pytest tests/`。
- 如果專案有配置覆蓋率工具，可使用 `pytest --cov=app tests/` 來檢視測試覆蓋率。
- 進行測試代碼生成時，請確保提供完整的 imports 與所需的 fixtures 設定。
