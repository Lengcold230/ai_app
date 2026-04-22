---
name: commit
description: "This skill provides guidelines and commands for committing and pushing code changes using Git. It ensures a standardized commit process, consistent author attribution (Antigravity), and clear commit message conventions."

---

## Description
This skill provides the structure and guidelines for executing Git operations, specifically focusing on `git commit` and `git push`. It sets the standards for author identity and commit message formatting to maintain a clean and understandable project history.

## Author Configuration
若專案尚未設定 Git 使用者身分，或需要強制指定 Agent 提交時的身分，請一律使用預設的設定：
- **User Name**: `Antigravity`
- **Email**: `Antigravity`

## Instructions

When instructed to commit or push code, follow these steps in order:

### 1. 確認並設定 Git 提交身分 (Identity Configuration)
在進行提交前，若發現尚未配置 Git 的 `user.name` 與 `user.email`，請先執行以下指令進行專案級別 (local) 的設定：
```bash
git config user.name "Antigravity"
git config user.email "Antigravity"
```

### 2. 暫存變更 (git add)
- 執行 `git status` 檢視所有修改過的檔案。
- **針對性暫存**：避免盲目使用 `git add .`。請根據這次提交的目的，將相關的檔案分批或單獨加入暫存區，確保 Commit 是原子性 (Atomic) 的。
```bash
git add <file1> <file2>
```

### 3. 撰寫提交訊息 (git commit)
提交訊息 (Commit Message) 應清晰、簡潔並說明變更目的。推薦遵循 Conventional Commits 規範，格式為 `type: description`：
- **Types (類型)**：
  - `feat`: 新增功能 (Feature)
  - `fix`: 修復 Bug
  - `docs`: 文件修改 (如 README.md 或 SKILL.md)
  - `style`: 程式碼格式修改（不影響邏輯，如空白、縮排）
  - `refactor`: 重構（非新增功能也非修復 Bug 的代碼變更）
  - `test`: 新增或修改測試案例
  - `chore`: 構建過程或輔助工具的變更
- **格式範例**：
```bash
git commit -m "feat: 實作使用者登入 API"
```
*註：訊息請根據上下文決定使用中文或英文，盡量簡明扼要。*

### 4. 推送變更 (git push)
- 提交完成後，將變更推送到遠端儲存庫。
- 若目前分支是第一次推送，請設定 upstream：
```bash
git push -u origin <branch-name>
```
- 若已設定過 upstream，則直接執行 `git push` 即可。

## Notes
- 在提交前，請確保程式碼可以正常運行，且若有測試請先確認測試通過。
- 如果推送時遇到衝突 (Conflicts)，請先拉取遠端變更 (`git pull`)，解決衝突後再進行提交與推送。
