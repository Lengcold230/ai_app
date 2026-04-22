---
name: models
description: "This skill provides the structure and guidelines for defining Data Models, Database Schemas, or Domain Models. It ensures that data structures, relationships, constraints, and data types are clearly documented for both frontend and backend development."
---

## Description
This skill provides the structure and guidelines for defining Data Models, Database Schemas, or Domain Models. It ensures that data structures, relationships, constraints, and data types are clearly documented for both frontend and backend development.

## Instructions
When writing or reviewing a Data Models document, ensure the following core sections and contents are included:

### 1. 模型概述 (Model Overview)
- 簡要說明這些資料模型所屬的業務領域 (Domain) 或系統模組。

### 2. 命名規範 (Naming Conventions)
- **資料表 / 集合名稱**：約定使用單數或複數、`snake_case` 或 `camelCase`（例如：`users`, `order_items`）。
- **欄位名稱**：約定特殊欄位的命名規則（例如：日期時間習慣以 `_at` 結尾如 `created_at`，布林值習慣以 `is_` 或 `has_` 開頭）。

### 3. 實體關係圖 (Entity-Relationship Diagram, ERD)
- 必須使用 Mermaid 語法繪製 ER Diagram，清楚展示各個資料模型之間的關聯性（一對一、一對多、多對多）。

### 4. 核心模型定義 (Core Model Definitions)
- 為每個主要的資料模型提供詳細的結構定義表。
- 定義表應包含以下重要屬性：
  - **欄位名稱 (Field Name)**
  - **資料型別 (Data Type)**：如 String, Integer, Boolean, JSON, UUID 等。
  - **必填 (Required/Nullable)**：是否允許為空值 (Null)。
  - **預設值 (Default Value)**
  - **描述 (Description)**：欄位的具體業務意義。
  - **約束條件 (Constraints)**：例如 Unique (唯一值), Primary Key (主鍵), Foreign Key (外鍵), 最大長度等。

#### 範例 (Example):
**Model: User (使用者)**
| Field Name | Data Type | Required | Default | Description | Constraints |
| --- | --- | --- | --- | --- | --- |
| `id` | UUID | Yes | (auto) | 唯一識別碼 | Primary Key |
| `email` | String | Yes | - | 使用者電子信箱 | Unique, Valid Email |
| `status` | Enum | Yes | 'active'| 帳號狀態 | Enum: 'active', 'suspended' |
| `created_at`| DateTime| Yes | now() | 建立時間 | |

### 5. 列舉型別與字典 (Enums & Dictionaries)
- 集中定義系統中使用的所有列舉值（Enum）及其對應的業務含義與字串/整數對應關係。
- 例如：`OrderStatus` (0: Pending, 1: Paid, 2: Shipped, 3: Completed, 4: Cancelled)。

### 6. 生命週期與狀態流轉 (Lifecycle & State Transitions) (視情況提供)
- 如果該模型具有複雜的狀態變化（例如：訂單狀態、文件審核流程），應提供狀態機 (State Machine) 說明，或使用 Mermaid 繪製狀態流轉圖 (State Diagram)。

### 7. 索引與效能考量 (Indexes & Performance) (針對資料庫模型)
- 標註哪些欄位需要建立索引 (Indexes) 以提升查詢效能。
- 若有頻繁的多欄位查詢需求，應說明複合索引 (Compound Indexes) 的設計。

## Notes
- Data Models are the core foundation of an application. Misaligned data models can lead to severe technical debt.
- Always ensure that the documented data models match the actual database schema, ORM definitions, or frontend TypeScript interfaces.
