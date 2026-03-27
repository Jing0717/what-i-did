請根據 `input/` 下所有 commits 和 notes，草擬 performance review 的指定段落。

要草擬的段落：$ARGUMENTS

如果 $ARGUMENTS 為空，請列出可草擬的段落讓 user 選擇：
1. SOW (Statement of Work)
2. Top 3 Contributions / Best Practice
3. Top 3 Lesson Learn
4. Top 3 Deliverables
5. AI-Native Usage Review & Insights
6. Summary
7. Goal for Next Half Year
8. Suggestion

---

根據指定段落，依照 `templates/review_template.md` 的格式草擬內容。

**草擬原則：**
- 使用第一人稱
- 內容要具體，盡量有數字或可量化的描述
- 如果資料不足，用 [TODO: 補充XXX] 標記需要 user 填寫的地方
- 草稿完成後，詢問 user：「這個方向對嗎？有什麼需要調整或補充的？」

**各段落特別注意：**

**SOW table**：
- 以月份為單位，整合當月跨 project 的主要工作
- Duration 格式：2025.10、2025.11、2025.12、2026.01...

**Top 3 Contributions**：
- Title 要簡潔有力（一句話）
- Description 要說明做了什麼、為什麼重要、影響是什麼

**Lesson Learn**：
- Describe issue 要具體描述問題情境
- Solution 是當下採取的行動
- Long-term solution 要有前瞻性

**AI-Native Usage**：
- 從 commits 中尋找任何 AI 工具相關的工作
- 也請 user 補充：用了哪些 AI 工具（Copilot、Claude、Cursor 等）、建立了幾個 skill、有沒有量化的效率提升
