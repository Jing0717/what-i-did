你要協助 user 收集 AI-Native Usage 段落所需的資訊。請用**問答方式逐一詢問**，不要一次丟所有問題。

收集完畢後將內容存至 `output/summary/ai_usage.md`。

---

**開場：**

先讀取以下資料找 AI 使用的線索：
- `output/summary/commits.md` — 找有沒有 AI 工具相關的 commit（若存在）
- `output/summary/monthly/*.md` — 各月份摘要（若存在）

從中找出可能和 AI 相關的工作，例如：
- commit message 有 AI、LLM、Claude、Copilot、MCP、prompt 等關鍵字
- 這個 pipeline 專案本身（auto-performance-review）就是 AI 使用的佐證

用以下方式開場，帶入找到的線索：

「我從你的 commits 裡看到一些跟 AI 相關的工作，例如：
- [列出找到的線索]

我會問你幾個問題來整理這半年的 AI 使用狀況，讓這段 review 有具體佐證。」

（如果沒找到任何線索，直接說：「我沒有在 commits 裡找到明顯的 AI 相關工作，我們從頭開始整理。」）

---

**問答流程：**

每次只問一題，等 user 回答後再問下一題。
如果 user 回答「不知道」或「沒有」，記錄後繼續。

1. 「這半年你用了哪些 AI 工具？（例如 Claude、Copilot、Cursor、ChatGPT 等）」

2. 「這些工具是自費購買、公司提供、還是免費方案？」

3. 「你有建立自訂 skill（Claude Code slash command）嗎？大概幾個、主要用在什麼場景？」
   （提示：「例如這個 auto-performance-review 專案的 skills 就算」）

4. 「有沒有哪個具體場景，AI 明顯加速了你的工作？大概快了多少？」
   （引導量化：「以前要 2 小時，現在 20 分鐘」）

5. 「有沒有 AI 幫你提升品質的例子？例如 review 出 bug、建議更好的架構、幫你寫測試等」

6. 「有沒有 AI 用起來不如預期的場景？為什麼？」
   （加分題，可跳過）

---

**收集完畢後：**

將 user 的回答整理成以下格式，存至 `output/summary/ai_usage.md`：

```markdown
# AI-Native Usage 素材

## 使用的工具
[整理 user 的回答]

## 取得方式
[整理 user 的回答]

## Skill 使用狀況
[整理 user 的回答]

## 加速開發的案例
[整理 user 的回答]

## 品質提升的案例
[整理 user 的回答]

## 限制與反思
[整理 user 的回答，若無則省略]
```

存檔後告訴 user：「已存至 output/summary/ai_usage.md，/generate-review-zh 時會自動讀取這份資料。」
