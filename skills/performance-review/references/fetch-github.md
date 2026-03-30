# fetch-github

從 GitHub 抓取近期 commits，儲存至 `input/commits/`。（可選，GitLab 用戶不需要）

---

## 執行前：確認 .env

先檢查專案根目錄是否有 `.env`，並確認以下欄位存在且非空：

| 欄位 | 說明 | 必填 |
|------|------|------|
| `GITHUB_TOKEN` | Personal Access Token，需要 `repo` 權限 | 是 |
| `GITHUB_USERNAME` | 你的 GitHub username | 否（未設定則自動從 API 取得）|

**缺少必填欄位時，逐一詢問 user 並寫入 `.env`。**

取得 Token 的方式：GitHub → 右上角頭像 → Settings → Developer settings → Personal access tokens → Tokens (classic) → 勾選 `repo` → Generate token。

---

## 詢問 user 的資訊

收集完資訊後，**直接用 Bash tool 執行指令**，不要叫 user 自己跑。

詢問：

1. 「你要抓整個 org、指定幾個 repo、還是所有你有權限的 repos？」
2. 若選 org：「org 的名稱是什麼？」
3. 若選 repo：「請提供 repo 的 path（格式：owner/repo-name），可以多個」
4. 「要抓幾個月的記錄？（預設 6 個月）」

---

## 執行方式

從**專案根目錄**執行（確保 `input/commits/` 的相對路徑正確）：

```bash
# 抓所有有權限的 repos
uv run --script skills/performance-review/scripts/fetch_github.py --mine

# 抓整個 org
uv run --script skills/performance-review/scripts/fetch_github.py --org <org-name>

# 指定特定 repos
uv run --script skills/performance-review/scripts/fetch_github.py -r owner/repo-a -r owner/repo-b

# 調整抓取區間（預設 6 個月）
uv run --script skills/performance-review/scripts/fetch_github.py --mine --months 3
```

---

## 執行結果

成功後會在 `input/commits/` 產生 YAML 檔案，每個 repo 一個檔案，格式與 fetch-gitlab 相同。

若某個 repo 回傳 404 或 409（空 repo），會略過並繼續（不中斷）。

完成後告訴 user：「已抓取 N 筆 commits，儲存至 input/commits/。建議下一步：/filter-commits。」
