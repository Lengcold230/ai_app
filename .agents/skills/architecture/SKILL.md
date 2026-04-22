---
name: architecture
description: "This skill provides the structure and guidelines for writing a comprehensive Architecture Design Document. It is used to ensure that all system architecture designs cover essential technical decisions, module structures, and data flows."
---

## Description
This skill provides the structure and guidelines for writing a comprehensive Architecture Design Document. It is used to ensure that all system architecture designs cover essential technical decisions, module structures, and data flows.

## Instructions
When writing or reviewing an Architecture Document (usually named `ARCHITECTURE.md`), ensure the following core sections and contents are included:

### 1. 系統概述 (System Overview)
- **架構目標 (Architecture Goals)**：系統的主要技術目標（如高可用性、低延遲、純客戶端運作等）。
- **系統邊界與上下文 (Context)**：系統與外部服務（API、第三方服務、資料庫）的互動關係。

### 2. 核心技術棧 (Technology Stack)
- **前端 (Frontend)**：使用的框架（如 React, Vue）、狀態管理（如 Zustand, Redux）、樣式解決方案（如 Tailwind, Vanilla CSS）。
- **後端 (Backend)**：使用的語言、框架（如 Node.js, Python, Go）。
- **資料庫與儲存 (Database & Storage)**：關聯式/非關聯式資料庫、快取機制（如 Redis）、本地儲存（如 LocalStorage）。
- **基礎設施 (Infrastructure)**：部署平台（如 AWS, Vercel, Docker）。

### 3. 目錄結構 (Directory Structure)
- 提供清晰的檔案與目錄結構樹狀圖（Directory Tree）。
- 簡單說明每個主要目錄的職責。

### 4. 系統架構圖與流程圖 (Architecture & Flow Diagrams)
- **系統架構圖 (System Architecture Diagram)**：使用 Mermaid 語法繪製系統組件之間的互動與關係。
- **資料流向圖 (Data Flow Diagram)**：描述核心業務邏輯的資料流轉過程。

### 5. 模組設計與元件劃分 (Module & Component Design)
- **核心模組 (Core Modules)**：系統主要拆分成哪些模組？各模組的職責為何？
- **共用元件 (Shared Components)**：哪些元件是跨模組共用的？

### 6. 狀態管理與資料結構 (State Management & Data Structures)
- **全局狀態 (Global State)**：定義應用程式中需要全局管理的狀態結構。
- **核心資料模型 (Data Models)**：主要業務物件的結構與型別定義。

### 7. 關鍵技術決策 (Architectural Decisions / ADRs)
- 記錄在設計過程中做出的關鍵技術選擇與其原因（Trade-offs）。
- 例如：為什麼選擇 Zustand 而不選 Redux？為什麼採用 Client-Side Rendering (CSR) 而不是 Server-Side Rendering (SSR)？

### 8. 安全性與效能考量 (Security & Performance)
- **安全性 (Security)**：身分驗證（Authentication）、授權（Authorization）、資料防護（如 XSS, CSRF 防禦）。
- **效能 (Performance)**：載入優化（Code Splitting, Lazy Loading）、快取策略。

## Notes
- An architecture document should be concise but comprehensive. It acts as the technical blueprint for the engineering team.
- Update the architecture document when significant refactoring or new external dependencies are introduced.
