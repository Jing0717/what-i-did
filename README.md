# Auto Performance Review

用 GitLab commits + 個人筆記，透過 Claude Code 互動產出 performance review。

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
```

### 3. 抓取 GitLab commits

三種方式擇一：

```bash
# 指定特定 repo
uv run auto-pr fetch -p mygroup/backend -p mygroup/frontend

# 整個 group（含 subgroups）
uv run auto-pr fetch --group mygroup

# 所有你有 membership 的 repos
uv run auto-pr fetch --mine
```

預設抓最近 6 個月，可用 `--months` 調整：

```bash
uv run auto-pr fetch --group mygroup --months 6
```

抓完的資料會存在 `input/commits/` 下，每個 project 一個 `.yaml` 檔。

### 4. 加入個人筆記（選填）

把這半年的工作筆記、記憶中的事、想放進 review 的素材，貼進：

```
input/notes/notes.md
```

格式不限，條列或段落都可以。

### 5. 開啟 Claude Code，開始互動

```bash
claude
```

Claude 會自動讀取 `input/` 下所有資料並顯示摘要。

## 可用 Skills

在 Claude Code 中輸入以下指令：

| 指令 | 說明 |
|------|------|
| `/summarize-project [name]` | 摘要某個 project 的 commits |
| `/worthy-commits` | 挑出值得放進 review 的工作 |
| `/draft-section [段落名稱]` | 草擬指定段落 |
| `/generate-review-zh` | 產出完整中文 review |
| `/generate-review-en` | 翻譯為英文版 |
| `/generate-ppt` | 產出 Marp 投影片 |

### 建議流程

```
/worthy-commits              ← 先看哪些 commits 值得提
/draft-section SOW           ← 草擬各段落，和 Claude 討論調整
/draft-section Top 3 Contributions
/generate-review-zh          ← 確認方向後產出完整版
/generate-review-en
/generate-ppt                ← 選填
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
│   ├── commits/                 # fetch 產出的 YAML（git ignored）
│   └── notes/                   # 個人筆記（git ignored）
├── output/                      # 產出的 review（git ignored）
├── .claude/commands/            # 自訂 skills
└── src/auto_pr/
    ├── cli.py
    └── fetch_gitlab.py
```
