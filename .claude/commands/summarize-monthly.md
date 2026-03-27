請讀取 `input/commits/*.yaml`、`input/issues/*.yaml`、`input/notes/*.md` 下所有資料，依照月份整理並產出 summary。

---

**步驟：**

1. 將所有 commits（依 `date` 欄位）和 issues（依 `date` 欄位）按月份分組
2. 每個月產出一個獨立的 markdown 檔案，存至 `output/summary/monthly/YYYY-MM.md`
3. 如果 `input/notes/` 有內容，將相關段落對應到月份（無法判斷月份的歸到最早的月份）

**每個月的格式：**

```markdown
# YYYY年MM月 工作摘要

## 當月主要工作
- [用一句話概括一個工作主題，例如：推進 OOO 功能開發並完成 API 整合]
- [另一個主題]
- ...

## GitLab Commits

### [project 名稱]
- [date] [commit message]（如有 body 補充在縮排下方）

## Redmine Issues

### [user_story 名稱]（project: [project]）
- [date] #[id] [subject]（[status]）

## 備註
（來自 notes 中與本月相關的內容，若無則省略此段）
```

**「當月主要工作」撰寫原則：**
- 從該月的 commits 和 issues 歸納出 2-5 個工作主題
- 每點一句話，說明做了什麼、目的是什麼
- 不要只是列工具或技術名稱，要說明背後的工作脈絡
- 這段是給 user 快速確認「這個月的記憶是否正確」用的，之後也會成為 review 的素材

**注意事項：**
- 同一個 project 的 commits 歸在一起
- 沒有 commits 也沒有 issues 的月份不產出檔案
- 產出後列出所有產出的檔案路徑，例如：
  ```
  output/summary/monthly/2025-10.md
  output/summary/monthly/2025-11.md
  ...
  ```
- 最後問 user：「要繼續進行 /summarize-commits 嗎？」
