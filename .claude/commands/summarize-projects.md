請讀取 `input/commits/*.yaml` 和 `input/issues/*.yaml` 下所有資料，依 project 整理並產出 `output/summary/projects.md`。

---

**每個 project 整理：**

1. 從 commits 的日期判斷該 project 的活躍區間（最早 ~ 最晚的 commit 日期）
2. 從 commits 和 issues 歸納這個 project 的主要工作內容
3. 標出最有代表性的 1-3 個貢獻

**輸出格式：**

```markdown
# Projects Summary

## [project 名稱]

**活躍期間：** 2025.10 ~ 2026.02
**Commits：** N 筆 ｜ **Issues：** M 筆

### 主要工作
- [一句話描述主要做了什麼]
- [另一個面向]

### 代表性貢獻
- [值得在 review 提的貢獻，說明為什麼重要]

---

## [下一個 project]
...

---

## SOW 建議填法

根據以上整理，SOW table 建議如下：

| Project / Works | Duration | Description |
|----------------|----------|-------------|
| [project 名稱] | 2025.10 ~ 2026.02 | [一句話 description] |
| [project 名稱] | 2026.01 ~ 2026.03 | [一句話 description] |
...
```

---

**注意事項：**
- 若同一個月有多個 project，每個 project 各占一列
- Duration 格式：`2025.10` 或 `2025.10 ~ 2026.02`（跨月則顯示區間）
- 產出後告訴 user：「已存至 output/summary/projects.md，可以直接編輯後作為 SOW 的填寫依據，或繼續執行 /summarize-monthly。」
