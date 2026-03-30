# Auto Performance Review

每次對話開始時，自動讀取 `input/` 目錄下的所有檔案並建立 context：

- `input/commits/*.yaml` — GitLab commits
- `input/issues/*.yaml` — Redmine issues
- `input/notes/*.md` — 個人筆記

讀取後列出已載入的檔案清單與簡要 summary。若 `input/` 是空的，提示先執行 fetch-gitlab 和 fetch-redmine。

使用 `skills/performance-review` skill 進行所有後續操作。
