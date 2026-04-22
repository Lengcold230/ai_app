---
name: prd
description: "This skill provides the structure and guidelines for writing a comprehensive Product Requirements Document (PRD). It is used to ensure that all PRDs generated or reviewed cover the essential aspects of product development, from background and objectives to success metrics and release plans."

---

## Description
This skill provides the structure and guidelines for writing a comprehensive Product Requirements Document (PRD). It is used to ensure that all PRDs generated or reviewed cover the essential aspects of product development, from background and objectives to success metrics and release plans.

## Instructions
When writing or reviewing a PRD, ensure the following core sections and contents are included:

### 1. 產品概述與背景 (Overview & Background)
- **專案背景 (Background)：** 為什麼要啟動這個專案？為了解決什麼商業問題或使用者痛點？
- **產品目標 (Objectives)：** 這個產品或功能上線後，預期達成什麼目標？（最好有可量化的指標，例如：提升轉換率 15%、減少客服進線量 20%）。
- **名詞解釋 (Glossary)：** 統一本文件中會用到的專有名詞，避免跨部門溝通產生誤解。

### 2. 目標使用者 (Target Audience & Personas)
- **使用者畫像 (User Persona)：** 這個產品是做給誰用的？他們的特徵、行為模式是什麼？
- **使用者場景 (User Scenarios)：** 在什麼情況下，使用者會需要使用這個功能？

### 3. 核心功能需求 (Functional Requirements)
- **功能列表 (Feature List)：** 條列式列出所有要開發的功能，並標註優先級（例如：P0 必須有、P1 最好有、P2 未來再做）。
- **User Story：** 以使用者的角度描述需求，格式通常為：「身為一個 [角色]，我想要 [功能]，以便於 [達到什麼目的]。」
- **業務邏輯與規則 (Business Rules)：** 詳細說明功能背後的運作規則。例如：密碼必須包含大小寫與數字、超過 3 次輸入錯誤鎖定帳號等。
- **邊界條件與例外處理 (Edge Cases & Exception Handling)：** 當網路斷線、資料為空、系統錯誤時，前端應該如何提示？

### 4. 使用者流程與介面 (User Flow & UI/UX)
- **流程圖 (Flowchart)：** 繪製使用者操作的步驟與系統判斷流程。
- **線框圖 (Wireframe) / UI 連結：** 提供設計稿的參考連結，確保工程師能對照開發。
- **頁面狀態說明 (Page States)：** 包含預設狀態、載入中 (Loading)、空白狀態 (Empty State)、錯誤狀態 (Error State)。

### 5. 非功能性需求 (Non-Functional Requirements)
- **效能需求 (Performance)：** 如頁面載入時間、API 回應時間限制。
- **相容性需求 (Compatibility)：** 支援的瀏覽器版本、裝置（手機/平板/電腦）、作業系統。
- **安全性需求 (Security)：** 資料加密層級、權限控管、防範攻擊等。
- **乘載量 (Capacity)：** 預期同時上線人數 (Concurrent Users) 或每日活躍用戶數 (DAU)。

### 6. 數據追蹤與指標 (Analytics & Success Metrics)
- **成功指標 (Success Metrics)：** 衡量這個功能是否成功的關鍵指標（如：點擊率、停留時間、完成結帳比例）。
- **埋點需求 (Event Tracking)：** 需要追蹤哪些按鈕點擊或頁面瀏覽，以便後續數據分析。

### 7. 依賴與限制 (Dependencies & Constraints)
- **系統相依性 (Dependencies)：** 是否需要依賴其他團隊的 API 或第三方服務（如：金流串接、社群登入）？
- **開發限制 (Constraints)：** 特定的技術限制或時程限制。

### 8. 里程碑與發布計畫 (Milestones & Release Plan)
- **預計時程 (Timeline)：** 開發、測試、上線的預估時間點。
- **發布策略 (Release Strategy)：** 一次性發布、A/B 測試或灰度發布（逐步開放）。

## Notes
- A PRD is a "living document". It should be updated continuously as requirements change during the development process.
- Always maintain a "Changelog" at the beginning or end of the document to track revisions.
