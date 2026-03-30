# collect-ai-usage

協助 user 收集 AI-Native Usage 段落所需的資訊。請用**問答方式逐一詢問**，不要一次丟所有問題。

收集完畢後將內容存至 `output/summary/ai_usage.md`。

---

**開場：**

先讀取 `output/summary/commits.md` 和 `output/summary/monthly/*.md`（若存在），找 AI 相關線索：
- commit message 有 AI、LLM、Claude、Copilot、MCP、prompt 等關鍵字
- auto-performance-review 專案本身就是 AI 使用的佐證

開場帶入找到的線索，或說「我沒有在 commits 裡找到明顯的 AI 相關工作，我們從頭開始整理。」

---

**問答流程（每次只問一題）：**

1. 「這半年你用了哪些 AI 工具？（例如 Claude、Copilot、Cursor、ChatGPT 等）」
2. 「這些工具是自費購買、公司提供、還是免費方案？」
3. 「你有建立自訂 skill（Claude Code slash command）嗎？大概幾個、主要用在什麼場景？」
4. 「有沒有哪個具體場景，AI 明顯加速了你的工作？大概快了多少？」（引導量化）
5. 「有沒有 AI 幫你提升品質的例子？例如 review 出 bug、建議更好的架構、幫你寫測試等」
6. 「有沒有 AI 用起來不如預期的場景？為什麼？」（加分題，可跳過）

---

**輸出格式：**

```markdown
# AI-Native Usage 素材

## 使用的工具
## 取得方式
## Skill 使用狀況
## 加速開發的案例
## 品質提升的案例
## 限制與反思（若無則省略）
```

存檔後告訴 user：「已存至 output/summary/ai_usage.md，/generate-review-zh 時會自動讀取這份資料。」
