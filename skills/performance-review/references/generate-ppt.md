# generate-ppt

讀取 `output/review_zh.md`（優先）或 `output/review_en.md`，產出 Marp 格式的 slides。

若兩個都不存在，告知 user 先執行 `/generate-review-zh`。

---

**Marp Slides 規則：**

1. 每個 review 段落對應 1-2 張投影片
2. 每張投影片內容簡潔——標題 + 3-5 個 bullet points
3. 在適合的地方加上視覺提示（HTML 註解，不顯示在投影片上）
4. 語言：中文（若 user 指定 `en` 則使用英文）

**投影片結構：**
```
封面 → SOW Overview → Top 3 Contributions → Top 3 Deliverables →
Lesson Learn → AI-Native Usage → Summary & Goals → Q&A
```

**輸出格式範例：**

```markdown
---
marp: true
theme: default
paginate: true
---

# 2026 H1 Performance Review
**[姓名]** | [日期]

---

## H1 Statement of Work

| Month | Key Projects |
|-------|-------------|
| Jan | ... |

<!-- 建議插入：可在此頁加入團隊合照或 project logo -->

---

## Top 3 Contributions

- **[貢獻 1]**: [一句話說明影響]
- **[貢獻 2]**: [一句話說明影響]
- **[貢獻 3]**: [一句話說明影響]

<!-- 建議插入：架構圖或 demo 截圖 -->
```

---

產出後存至 `output/slides.md`，告訴 user：

「PPT slides 已存至 output/slides.md（Marp 格式）。

轉換方式：
- VS Code：安裝 Marp for VS Code extension
- CLI：`npx @marp-team/marp-cli output/slides.md --pptx`
- 線上：至 https://marp.app 貼上內容」
