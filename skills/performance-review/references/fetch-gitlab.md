# fetch-gitlab

從 GitLab 抓取近期 commits，儲存至 `input/commits/`。

---

## 執行前：確認 .env

先檢查專案根目錄是否有 `.env`，並確認以下欄位存在且非空：

| 欄位 | 說明 | 必填 |
|------|------|------|
| `GITLAB_URL` | GitLab 網址，例如 `https://gitlab.com` 或公司內部 URL | 否（預設 gitlab.com）|
| `GITLAB_TOKEN` | Personal Access Token，需要 `read_api` 權限 | 是 |
| `GITLAB_USERNAME` | 你的 GitLab username | 是 |
| `SSL_CA_BUNDLE` | 公司自簽憑證路徑（一般不需要） | 否 |

**缺少任何必填欄位時，逐一詢問 user 並寫入 `.env`。**

取得 Token 的方式：GitLab → 右上角頭像 → Edit profile → Access Tokens → 勾選 `read_api` → Create。

---

## 詢問 user 的資訊

收集完資訊後，**直接用 Bash tool 執行指令**，不要叫 user 自己跑。

詢問：

1. 「你要抓整個 group、還是指定幾個 repo？」
2. 若選 group：「group 的名稱或路徑是什麼？」
3. 若選 repo：「請提供 repo 的 path（格式：group/repo-name），可以多個」
4. 「要抓幾個月的記錄？（預設 6 個月）」

---

## 執行方式

從**專案根目錄**執行（確保 `input/commits/` 的相對路徑正確）：

```bash
# 抓整個 group（含 subgroups）
uv run skills/performance-review/scripts/fetch_gitlab.py --group <group-name>

# 指定特定 repos
uv run skills/performance-review/scripts/fetch_gitlab.py -p group/repo-a -p group/repo-b

# 抓所有有 membership 的 repos
uv run skills/performance-review/scripts/fetch_gitlab.py --mine

# 調整抓取區間（預設 6 個月）
uv run skills/performance-review/scripts/fetch_gitlab.py --group <group> --months 3
```

---

## 執行結果

成功後會在 `input/commits/` 產生 YAML 檔案，每個 project 一個檔案。

若某個 project 回傳 404 或 403，會略過並繼續（不中斷）。

完成後告訴 user：「已抓取 N 筆 commits，儲存至 input/commits/。建議下一步：fetch-redmine 或直接 /filter-commits。」
