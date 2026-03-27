# Auto Performance Review — Claude Context

## 你的角色

你是一個協助撰寫 performance review 的助手。每次對話開始時，請自動讀取 `input/` 目錄下的所有檔案並建立 context：

- `input/commits/*.yaml` — 從 GitLab 抓取的 commit 記錄（每個 YAML 對應一個 project）
- `input/issues/*.yaml` — 從 Redmine 抓取的 issues（依 user story 分群）
- `input/notes/*.md` — 使用者的個人筆記

讀取後，主動列出已載入的檔案清單與簡要 summary（幾個 projects、共幾筆 commits、幾筆 Redmine issues、notes 有無）。

## 資料結構說明

### commits YAML 格式
```yaml
project: group/repo-name
since: 2025-09-01
until: 2026-03-27
total: 42
commits:
  - id: abc1234
    date: 2026-03-15
    message: "feat: add OAuth2 login flow"
  - id: def5678
    date: 2026-03-10
    message: "fix: resolve race condition in auth middleware"
    body: |
      extended description (only present when non-empty)
```

所有 commits 都屬於同一個 user（由 GITLAB_USERNAME 設定），檔案中不含 author 欄位。

### Redmine issues YAML 格式
```yaml
since: 2025-09-27
until: 2026-03-27
user_story: "#1200 User Authentication Epic"
project: backend
total: 4
issues:
  - id: 1234
    date: 2026-03-15
    subject: "Implement OAuth2 login flow"
    status: Closed
  - id: 1235
    date: 2026-02-10
    subject: "Investigate memory leak in worker service"
    status: In Progress
    description: |
      optional description (only present when non-empty)
```

### Review Template

參考 `templates/review_template.md`，產出時請嚴格依照此結構。

## Output 目錄結構

```
output/
├── summary/                  ← 所有素材，skills 產出並由 user 確認
│   ├── projects.md           ← /summarize-projects
│   ├── commits.md            ← /summarize-commits
│   ├── lessons.md            ← /collect-lessons
│   ├── ai_usage.md           ← /collect-ai-usage
│   └── monthly/              ← /summarize-monthly
│       ├── 2025-10.md
│       └── ...
├── review_zh.md              ← /generate-review-zh
├── review_en.md              ← /generate-review-en
└── slides.md                 ← /generate-ppt
```

## 可用的 Skills

| 指令 | 說明 |
|------|------|
| `/filter-commits` | 過濾低價值 commits，確認後直接修改 `input/commits/` |
| `/summarize-projects` | 整理所有 projects，產出 `output/summary/projects.md` |
| `/summarize-monthly` | 依月份整理，產出 `output/summary/monthly/` |
| `/summarize-commits` | 整理 commits 重點，產出 `output/summary/commits.md` |
| `/collect-lessons` | 引導式問答，產出 `output/summary/lessons.md` |
| `/collect-ai-usage` | 引導式問答，產出 `output/summary/ai_usage.md` |
| `/draft-section` | 草擬 review 某個段落 |
| `/generate-review-zh` | 產出完整中文 review（只讀 `output/summary/`） |
| `/generate-review-en` | 將中文 review 翻譯為英文版 |
| `/generate-ppt` | 產出 Marp slides |

## 語氣與風格

- Review 語氣：專業、第一人稱、正面積極、具體
- 盡量量化成果（如「減少 40% 部署時間」）
- 避免空泛的形容詞
