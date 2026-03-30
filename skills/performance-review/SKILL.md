---
name: performance-review
description: End-to-end pipeline for writing a half-year performance review. Fetches data from GitLab commits and Redmine issues, summarizes work by project and month, collects lessons learned and AI usage via Q&A, then generates a complete review in Chinese and English with optional Marp slides. Use when the user wants to prepare, draft, or generate a performance review.
compatibility: Designed for Claude Code. Requires input/commits/*.yaml and input/issues/*.yaml fetched from GitLab and Redmine.
---

# Performance Review Pipeline

A step-by-step pipeline that transforms raw GitLab commits and Redmine issues into a polished performance review.

## Workflow

Run steps in order, or jump to any step individually:

| Step | Command | Output |
|------|---------|--------|
| 0 | setup | `input/`, `output/` directories + `.gitignore` |
| 0a | fetch-gitlab | `input/commits/*.yaml` |
| 0b | fetch-redmine | `input/issues/*.yaml` |
| 1 | `/filter-commits` | Clean up `input/commits/*.yaml` |
| 2 | `/summarize-projects` | `output/summary/projects.md` |
| 3 | `/summarize-monthly` | `output/summary/monthly/YYYY-MM.md` |
| 4 | `/summarize-commits` | `output/summary/commits.md` |
| 5 | `/collect-lessons` | `output/summary/lessons.md` |
| 6 | `/collect-ai-usage` | `output/summary/ai_usage.md` |
| 7 | `/draft-section [name]` | Draft a specific section |
| 8 | `/generate-review-zh` | `output/review_zh.md` |
| 9 | `/generate-review-en` | `output/review_en.md` |
| 10 | `/generate-ppt` | `output/slides.md` |

## Setup

When a user starts for the first time, run through these steps before anything else. **Run all commands directly using the Bash tool — do not ask the user to run them.**

**1. Run setup script**

直接執行（不要叫 user 自己跑）：

```bash
bash skills/performance-review/scripts/setup.sh
```

建立的結構：
```
input/
├── commits/    ← populated by fetch-gitlab
├── issues/     ← populated by fetch-redmine
└── notes/      ← user adds .md files manually (optional)
output/
└── summary/
    └── monthly/
```

**2. Copy CLAUDE.md**

直接執行：

```bash
cp skills/performance-review/assets/CLAUDE.md.example CLAUDE.md
```

這讓 Claude Code 每次對話開始時自動載入 input/ 的資料。

**3. Personal notes (optional)**

詢問 user：「有沒有想補充的筆記？例如跨團隊協作、事故處理、想特別提的事情，可以用任何格式放到 input/notes/ 下。」

**4. Fetch data**

執行 fetch-gitlab 和 fetch-redmine 抓取資料（見 [fetch-gitlab](references/fetch-gitlab.md) 和 [fetch-redmine](references/fetch-redmine.md)）。

## Input Data Format

- **`input/commits/*.yaml`** — one file per GitLab project, contains commit history
- **`input/issues/*.yaml`** — Redmine issues grouped by user story
- **`input/notes/*.md`** — personal notes added by the user

## Step Instructions

Each step's detailed instructions are in `references/`:

- [fetch-gitlab](references/fetch-gitlab.md)
- [fetch-redmine](references/fetch-redmine.md)
- [filter-commits](references/filter-commits.md)
- [summarize-projects](references/summarize-projects.md)
- [summarize-monthly](references/summarize-monthly.md)
- [summarize-commits](references/summarize-commits.md)
- [collect-lessons](references/collect-lessons.md)
- [collect-ai-usage](references/collect-ai-usage.md)
- [draft-section](references/draft-section.md)
- [generate-review-zh](references/generate-review-zh.md)
- [generate-review-en](references/generate-review-en.md)
- [generate-ppt](references/generate-ppt.md)

## General Guidelines

- Review tone: professional, first-person, positive, specific
- Quantify results wherever possible (e.g. "reduced deployment time by 40%")
- Use `<!-- TODO: ... -->` markers where data is missing
- Follow `skills/performance-review/assets/review_template.md` for section structure
