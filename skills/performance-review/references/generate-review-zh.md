# generate-review-zh

讀取 `output/summary/` 下所有資料，產出完整的中文 performance review。

**讀取來源：**
- `output/summary/projects.md` — 各 project 概覽與 SOW 建議
- `output/summary/commits.md` — commits 重點（Tier 1 / Tier 2）
- `output/summary/monthly/*.md` — 各月份工作摘要
- `output/summary/lessons.md` — Lesson Learn 素材（若存在）
- `output/summary/ai_usage.md` — AI-Native 使用素材（若存在）
- `skills/performance-review/assets/review_template.md` — 輸出格式模板

若缺少關鍵檔案，提醒 user 先執行對應指令：
- 缺 `projects.md` → `/summarize-projects`
- 缺 `commits.md` → `/summarize-commits`
- 缺 `monthly/` → `/summarize-monthly`
- 缺 `lessons.md` → `/collect-lessons`
- 缺 `ai_usage.md` → `/collect-ai-usage`

---

**產出規則：**

1. 嚴格按照 template 的段落順序和格式
2. 語氣：專業、積極、第一人稱（「我」）
3. 盡量量化（例如：「將部署時間從 20 分鐘縮短至 5 分鐘」）
4. 資料不足的地方，用 `<!-- TODO: 補充 [具體說明] -->` 標記
5. 適合插入視覺內容的地方加上提示：
   `<!-- 建議插入：系統架構圖 -->`

**各段落資料來源：**
- **SOW table** → `projects.md` SOW 建議 + `monthly/` 補充
- **Top 3 Contributions** → `commits.md` Tier 1
- **Lesson Learn** → `lessons.md`
- **Top 3 Deliverables** → `commits.md` Tier 1 中最有具體產出的項目
- **AI-Native** → `ai_usage.md`
- **Summary** → 整合所有段落核心亮點，3-5 句話
- **Goals** → 根據當前工作方向推斷，加 TODO 讓 user 確認
- **Suggestion** → 從 `lessons.md` 的 long-term solution 延伸

---

產出後存至 `output/review_zh.md`，告訴 user：「中文 review 已存至 output/review_zh.md，請確認 TODO 標記的部分。完成後可執行 /generate-review-en 產出英文版。」
