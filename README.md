# Auto Performance Review

用 GitLab commits + Redmine issues + 個人筆記，透過 Claude Code 互動產出 performance review。

## 前置需求

- [uv](https://docs.astral.sh/uv/)
- [Claude Code](https://claude.ai/code)

## 快速開始

### 1. 初始化目錄結構

```bash
uv run skills/performance-review/scripts/setup.py
```

建立 `input/`、`output/` 等所需目錄，並設定 `.gitignore`。

### 2. 複製 CLAUDE.md

```bash
cp skills/performance-review/assets/CLAUDE.md.example CLAUDE.md
```

讓 Claude Code 每次對話開始時自動載入 `input/` 的資料。

### 3. 開啟 Claude Code

```bash
claude
```

告訴 Claude 你想開始準備 performance review，它會引導你完成所有步驟——包括設定 API 憑證、抓取資料、填寫筆記，直到產出最終的 review。

---

## 完整流程（Claude 會自動引導）

| 步驟 | 說明 |
|------|------|
| **fetch-gitlab** | 抓取 GitLab commits（會引導設定 `.env`） |
| **fetch-redmine** | 抓取 Redmine issues（會引導設定 `.env`） |
| **filter-commits** | 過濾低價值 commits（merge、version bump 等） |
| **summarize-projects** | 整理各 project 概覽，產出 SOW 建議 |
| **summarize-monthly** | 依月份整理工作摘要 |
| **summarize-commits** | 分析 commits 重點，分 Tier 整理 |
| **collect-lessons** | 引導式問答，收集 Lesson Learn |
| **collect-ai-usage** | 引導式問答，收集 AI 使用狀況 |
| **generate-review-zh** | 產出完整中文 review |
| **generate-review-en** | 翻譯為英文版 |
| **generate-ppt** | 產出 Marp 投影片（選填） |

---

## 個人筆記

在 `input/notes/` 放 `.md` 檔案，補充 commits 看不出來的工作脈絡：

```
input/notes/notes.md
```

格式不限，例如：
```
- Q4 跨部門 API 整合，和 infra team 來回討論了三週
- 幫新人 onboarding，帶了兩個人
- 主導 incident 處理，寫了 post-mortem
```

---

## 輸出

| 檔案 | 說明 |
|------|------|
| `output/review_zh.md` | 中文 performance review |
| `output/review_en.md` | 英文版 |
| `output/slides.md` | Marp 投影片 |

將 slides 轉為 PPT：
```bash
npx @marp-team/marp-cli output/slides.md --pptx
```
或在 VS Code 安裝 [Marp for VS Code](https://marketplace.visualstudio.com/items?itemName=marp-team.marp-vscode) 直接預覽匯出。

---

## 專案結構

```
.
├── CLAUDE.md                          # Claude Code 自動載入的 context（從 assets/ 複製）
├── .env                               # API 憑證（git ignored）
├── .env.example                       # 環境變數範本
├── input/
│   ├── commits/                       # fetch-gitlab 產出（git ignored）
│   ├── issues/                        # fetch-redmine 產出（git ignored）
│   └── notes/                         # 個人筆記（git ignored）
├── output/                            # 所有產出（git ignored）
│   ├── summary/
│   │   ├── projects.md
│   │   ├── commits.md
│   │   ├── lessons.md
│   │   ├── ai_usage.md
│   │   └── monthly/
│   ├── review_zh.md
│   ├── review_en.md
│   └── slides.md
└── skills/
    └── performance-review/
        ├── SKILL.md                   # Skill 入口
        ├── scripts/
        │   ├── setup.py               # 初始化目錄結構
        │   ├── fetch_gitlab.py        # 抓取 GitLab commits
        │   └── fetch_redmine.py       # 抓取 Redmine issues
        ├── references/                # 各步驟詳細指令
        │   ├── fetch-gitlab.md
        │   ├── fetch-redmine.md
        │   ├── filter-commits.md
        │   ├── summarize-projects.md
        │   ├── summarize-monthly.md
        │   ├── summarize-commits.md
        │   ├── collect-lessons.md
        │   ├── collect-ai-usage.md
        │   ├── draft-section.md
        │   ├── generate-review-zh.md
        │   ├── generate-review-en.md
        │   └── generate-ppt.md
        └── assets/
            ├── CLAUDE.md.example      # 複製到專案根目錄使用
            └── review_template.md     # Review 結構模板
```
