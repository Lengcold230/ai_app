# 日式求籤祈福系統 - 資料模型設計文件 (Data Models)

## 1. 模型概述 (Model Overview)
本文件定義「日式求籤祈福系統」所需的核心資料模型。由於系統設計為輕量化且功能明確，目前的資料領域主要集中於「求籤紀錄」，負責儲存使用者每次抽籤的結果，以便後續讀取與顯示歷史紀錄。

## 2. 命名規範 (Naming Conventions)
- **資料表名稱**：採用小寫、複數形式與 `snake_case`（例如：`fortune_records`）。
- **欄位名稱**：採用 `snake_case`，時間相關欄位統一以 `_at` 結尾（例如：`created_at`）。

## 3. 實體關係圖 (Entity-Relationship Diagram, ERD)
目前系統為單一資料表架構，用於紀錄所有的抽籤結果。未來若實作會員登入系統，將可擴充 `users` 資料表並與 `fortune_records` 建立一對多關聯。

```mermaid
erDiagram
    fortune_records {
        INTEGER id PK "唯一識別碼"
        VARCHAR result "抽籤吉凶結果"
        TEXT poem "籤詩主要內容"
        TEXT details "各項運勢細節 (JSON字串)"
        DATETIME created_at "抽籤時間"
    }
```

## 4. 核心模型定義 (Core Model Definitions)

### Model: FortuneRecord (求籤紀錄)
負責儲存每次成功搖籤後的籤詩結果與相關細節。

| Field Name | Data Type | Required | Default | Description | Constraints |
| --- | --- | --- | --- | --- | --- |
| `id` | Integer | Yes | (auto) | 唯一識別碼 | Primary Key, Auto Increment |
| `result` | String | Yes | - | 抽籤結果（大吉、吉等） | Max Length: 20 |
| `poem` | String (Text) | Yes | - | 籤詩的詩句或主文內容 | - |
| `details` | JSON/Text | Yes | - | 各項運勢（如：願望、戀愛、健康、失物等）的 JSON 字串 | - |
| `created_at`| DateTime | Yes | now() | 抽籤當下的日期與時間 | - |

## 5. 列舉型別與字典 (Enums & Dictionaries)

### Enum: FortuneResult (抽籤吉凶結果)
這些列舉值代表了求籤結果的可能性，亦是系統機率計算的基礎分類。

| Enum Code | String Value | Description |
| --- | --- | --- |
| `DAIKICHI` | '大吉' | 運勢極佳 (15%) |
| `KICHI` | '吉' | 運勢良好 (20%) |
| `CHUKICHI` | '中吉' | 運勢中上 (20%) |
| `SHOKICHI` | '小吉' | 運勢平穩小吉 (15%) |
| `SUEKICHI` | '末吉' | 運勢漸入佳境 (15%) |
| `KYO` | '凶' | 運勢不佳需留意 (10%) |
| `DAIKYO` | '大凶' | 運勢極差需防範 (5%) |

*註：機率設定將實作於後端抽籤邏輯中。*

## 6. 生命週期與狀態流轉 (Lifecycle & State Transitions)
求籤紀錄屬於**唯讀且單向寫入 (Write-Once / Append-Only)** 的資料特性。
- 資料在使用者完成搖籤時寫入資料庫。
- 寫入後即不再進行修改或狀態轉換。未來若實作刪除歷史紀錄功能，才會有刪除 (Delete) 的生命週期。

## 7. 索引與效能考量 (Indexes & Performance)
- **索引設計**：針對 `fortune_records` 資料表中的 `created_at` 欄位建立索引 (Index)。
  - **原因**：根據 PRD 規定，歷史紀錄必須「依時間倒序排列」顯示給使用者。隨著資料量增加，在 `created_at` 欄位上建立索引能大幅提升 `ORDER BY created_at DESC` 的查詢效能。
