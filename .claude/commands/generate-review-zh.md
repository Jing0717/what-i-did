請依以下優先順序讀取資料，產出完整的中文 performance review：

1. **優先**：`output/summary/*.md` — 已經過 user 確認的月份摘要（若存在）
2. **補充**：`input/commits/*.yaml`、`input/issues/*.yaml` — 原始資料（補充 summary 未涵蓋的細節）
3. `input/notes/*.md` — 個人筆記
4. `templates/review_template.md` — 輸出格式模板

若 `output/summary/` 不存在或為空，請提醒 user 先依序執行以下指令確認資料後再產出：
`/summarize-projects` → `/summarize-monthly` → `/summarize-commits`

---

**產出規則：**

1. 嚴格按照 template 的段落順序和格式
2. 語氣：專業、積極、第一人稱（「我」）
3. 盡量量化（例如：「將部署時間從 20 分鐘縮短至 5 分鐘」）
4. 資料不足的地方，用 `<!-- TODO: 補充 [具體說明需要什麼資訊] -->` 標記
5. 在適合插入視覺內容的地方加上提示，例如：
   `<!-- 建議插入：系統架構圖（可截圖自 Confluence 或 draw.io）-->`
   `<!-- 建議插入：API spec 截圖或 Swagger UI -->`
   `<!-- 建議插入：監控 dashboard 截圖（顯示效能改善前後對比）-->`

**各段落資料來源策略：**

- **SOW table**：從 commits 的日期分佈，依月份整理主要工作
- **Top 3 Contributions**：從 Tier 1 commits 選最有代表性的三個
- **Lesson Learn**：優先從 notes 找，其次從 bug fix / hotfix commits 推斷
- **Deliverables**：選三個最具體、有產出物的工作
- **AI-Native**：從 commits 找 AI 相關工作 + notes 中的 AI 使用紀錄
- **Summary**：整合所有段落的核心亮點，3-5 句話
- **Goals**：根據當前工作方向合理推斷，加 TODO 讓 user 確認
- **Suggestion**：從 Lesson Learn 的 long-term solution 延伸

---

產出完整 markdown 後，存至 `output/review_zh.md`，並告訴 user：
「中文 review 已存至 output/review_zh.md，請確認內容，特別是 TODO 標記的部分需要補充。完成後可執行 /generate-review-en 產出英文版。」
