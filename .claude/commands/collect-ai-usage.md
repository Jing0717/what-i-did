你要協助 user 收集 AI-Native Usage 段落所需的資訊。請用**問答方式逐一詢問**，不要一次丟所有問題。

收集完畢後將內容存至 `input/notes/ai_usage.md`。

---

**問答流程：**

依序問以下問題，每次只問一題，等 user 回答後再問下一題。
如果 user 回答「不知道」或「沒有」，記錄下來後繼續下一題。

1. 「這半年你用了哪些 AI 工具？（例如 Claude、Copilot、Cursor、ChatGPT 等，列出來就好）」

2. 「這些工具是自費購買、公司提供、還是免費方案？有的話說一下哪個工具怎麼取得的」

3. 「你有在 Claude Code 建立自訂 skill 嗎？大概建了幾個、主要用在什麼場景？」
   （如果 user 不確定，提示：「例如自動化某個流程、產生固定格式的文件、輔助 code review 等」）

4. 「有沒有哪個具體的場景，用 AI 明顯加速了你的工作？大概快了多少？」
   （引導 user 量化，例如：「以前要 2 小時，現在 20 分鐘」）

5. 「有沒有 AI 幫你提升品質的例子？例如 review 出 bug、建議更好的架構、幫你寫測試等」

6. 「有沒有 AI 用起來不如預期、或你刻意不用 AI 的場景？為什麼？」
   （這題加分項，讓 review 更有深度，user 可以跳過）

---

**收集完畢後：**

將 user 的回答整理成以下格式，存至 `input/notes/ai_usage.md`：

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

存檔後告訴 user：「已存至 input/notes/ai_usage.md，/generate-review-zh 時會自動讀取這份資料。」
