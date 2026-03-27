請讀取 `output/review_zh.md`（中文版 review），將其翻譯並改寫為英文版。

如果 `output/review_zh.md` 不存在，請告知 user 先執行 `/generate-review-zh`。

---

**翻譯原則：**

1. 不是逐字翻譯，而是「專業改寫」——符合英文 performance review 的語氣和慣用表達
2. 技術術語保留英文原文
3. 量化數字完整保留
4. `<!-- TODO: ... -->` 和 `<!-- 建議插入：... -->` 的 HTML 註解也要翻譯成英文
5. 段落標題維持英文（template 本來就是英文）

**慣用英文表達參考：**
- 「負責開發」→ "led the development of" / "owned the implementation of"
- 「優化效能」→ "improved performance by X%" / "reduced latency from X to Y"
- 「與團隊協作」→ "collaborated cross-functionally with"
- 「建立流程」→ "established / standardized the workflow for"
- 「解決問題」→ "identified and resolved" / "diagnosed and mitigated"

---

產出完整英文 markdown 後，存至 `output/review_en.md`，並告訴 user：
「英文 review 已存至 output/review_en.md。如需產出 PPT slides，可執行 /generate-ppt。」
