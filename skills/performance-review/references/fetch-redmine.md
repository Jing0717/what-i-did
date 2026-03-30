# fetch-redmine

從 Redmine 抓取你建立的 issues，依 user story 分群後儲存至 `input/issues/`。

---

## 執行前：確認 .env

先檢查專案根目錄是否有 `.env`，並確認以下欄位存在且非空：

| 欄位 | 說明 | 必填 |
|------|------|------|
| `REDMINE_URL` | Redmine 網址，例如 `https://redmine.example.com` | 是 |
| `REDMINE_API_KEY` | Redmine API Key | 是 |
| `SSL_CA_BUNDLE` | 公司自簽憑證路徑（一般不需要） | 否 |

**缺少任何必填欄位時，逐一詢問 user 並寫入 `.env`。**

取得 API Key 的方式：Redmine → 右上角帳號 → My account → 右側 API access key → Show。

---

## 執行方式

確認 `.env` 設定完成後，**直接用 Bash tool 執行**，不要叫 user 自己跑：

```bash
# 預設抓 6 個月
uv run skills/performance-review/scripts/fetch_redmine.py

# 調整抓取區間
uv run skills/performance-review/scripts/fetch_redmine.py --months 3
```

---

## 執行結果

成功後會在 `input/issues/` 產生 YAML 檔案，每個 user story 一個檔案：
- `redmine_story_<id>_<slug>.yaml` — 有所屬 user story 的 issues
- `redmine_no_story.yaml` — 沒有 parent issue 的 issues

完成後告訴 user：「已抓取 N 筆 issues，儲存至 input/issues/。建議下一步：/filter-commits。」
