# Auto Performance Review

用 GitLab commits + Redmine issues + 個人筆記，透過 Claude Code 互動產出 performance review。

## 前置需求

- Python 3.11+
- [uv](https://docs.astral.sh/uv/)
- [Claude Code](https://claude.ai/code)

## 快速開始

### 1. 安裝依賴

```bash
uv sync
```

### 2. 設定環境變數

```bash
cp .env.example .env
```

編輯 `.env`：

```
GITLAB_URL=https://gitlab.com      # 或你的 self-hosted GitLab URL
GITLAB_TOKEN=your_token_here       # Personal Access Token（需要 read_api 權限）
GITLAB_USERNAME=your_username      # 你的 GitLab 帳號名稱

REDMINE_URL=https://redmine.yourcompany.com
REDMINE_API_KEY=your_api_key_here  # My account → API access key

# 公司內網有 self-signed 憑證時設定，未設定則停用 SSL 驗證
# SSL_CA_BUNDLE=/path/to/company-ca.pem
```

### 3. 抓取資料

```bash
# GitLab commits（三種方式擇一）
uv run auto-pr fetch-gitlab --group mygroup
uv run auto-pr fetch-gitlab -p mygroup/backend -p mygroup/frontend
uv run auto-pr fetch-gitlab --mine

# Redmine issues
uv run auto-pr fetch-redmine
```

預設抓最近 6 個月，可用 `--months` 調整。

抓完的資料：
- `input/commits/` — 每個 GitLab project 一個 `.yaml`
- `input/issues/` — 每個 Redmine user story 一個 `.yaml`

### 4. 整理 input 資料

**這步很重要**，花幾分鐘檢查並清理，產出品質會更好。

**整理 GitLab commits（`input/commits/`）：**
- 刪除不相關或不重要的 project 檔案
- 可以刪除單一 commit 記錄（例如純 config 調整、版本 bump）

**整理 Redmine issues（`input/issues/`）：**
- 刪除沒有實際參與的 user story 檔案
- 可以刪除單一 issue 記錄（例如只是建了 ticket 但沒跟進的）

### 5. 補充個人筆記

把這半年記憶中的事、commits 裡看不出來的工作、想特別強調的貢獻，貼進：

```
input/notes/notes.md
```

格式不限，條列或段落都可以。例如：

```
- Q4 跨部門 API 整合，和 infra team 來回討論了三週
- 幫新人 onboarding，帶了兩個人
- 主導 incident 處理，寫了 post-mortem
```

### 6. 開啟 Claude Code，開始互動

```bash
claude
```

Claude 會自動讀取 `input/` 下所有資料並顯示 summary。

## 可用 Skills

在 Claude Code 中輸入以下指令：

| 指令 | 說明 |
|------|------|
| `/filter-commits` | 過濾低價值 commits，確認後直接修改 `input/commits/` |
| `/summarize-projects` | 整理所有 projects 的活躍期間與主要貢獻，產出 SOW 建議填法 |
| `/summarize-monthly` | 依月份整理工作摘要，存至 `output/summary/` |
| `/summarize-commits` | 整理所有 commits 重點，分 Tier 存至 `output/summary/commits.md` |
| `/collect-lessons` | 引導式問答收集 Lesson Learn，存至 `input/notes/lessons.md` |
| `/collect-ai-usage` | 引導式問答收集 AI-Native 使用狀況，存至 `input/notes/ai_usage.md` |
| `/draft-section [段落名稱]` | 草擬指定段落 |
| `/generate-review-zh` | 產出完整中文 review |
| `/generate-review-en` | 翻譯為英文版 |
| `/generate-ppt` | 產出 Marp 投影片 |

### 建議流程

```
/filter-commits                      ← 過濾低價值 commits（merge、version bump 等）
/summarize-projects                  ← 整理所有 projects，產出 SOW 建議填法
/summarize-monthly                   ← 依月份整理，有缺漏可直接編輯 output/summary/
/summarize-commits                   ← 整理 commits 重點，分 Tier 存至 output/summary/commits.md
/collect-lessons                     ← 問答收集 Lesson Learn（需要 user 主導）
/collect-ai-usage                    ← 問答收集 AI 使用狀況（需要 user 主導）
/draft-section SOW                   ← 草擬各段落，來回討論調整
/draft-section Top 3 Contributions
/generate-review-zh                  ← 方向確認後產出完整版（優先讀 output/summary/）
/generate-review-en                  ← 產出英文版
/generate-ppt                        ← 產出投影片（選填）
```

## 輸出

產出檔案存在 `output/`：

| 檔案 | 說明 |
|------|------|
| `output/review_zh.md` | 中文 performance review |
| `output/review_en.md` | 英文版 |
| `output/slides.md` | Marp 投影片（執行 `/generate-ppt` 後） |

### 將 slides 轉為 PPT

```bash
# 需要 Node.js
npx @marp-team/marp-cli output/slides.md --pptx
```

或在 VS Code 安裝 [Marp for VS Code](https://marketplace.visualstudio.com/items?itemName=marp-team.marp-vscode) 直接預覽匯出。

## 專案結構

```
auto-performance-review/
├── .env.example
├── CLAUDE.md                    # Claude Code context 設定
├── templates/
│   └── review_template.md       # Review 結構模板
├── input/
│   ├── commits/                 # fetch-gitlab 產出（git ignored）
│   ├── issues/                  # fetch-redmine 產出（git ignored）
│   └── notes/                   # 個人筆記（git ignored）
├── output/
│   ├── summary/                 # 所有 skills 的中間產出（git ignored）
│   │   ├── projects.md
│   │   ├── commits.md
│   │   ├── lessons.md
│   │   ├── ai_usage.md
│   │   └── monthly/
│   ├── review_zh.md             # 最終中文 review（git ignored）
│   ├── review_en.md             # 最終英文 review（git ignored）
│   └── slides.md                # Marp 投影片（git ignored）
├── .claude/commands/            # 自訂 skills
└── src/auto_pr/
    ├── cli.py
    ├── fetch_gitlab.py
    └── fetch_redmine.py
```
