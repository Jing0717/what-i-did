你要協助 user 回想並整理這半年的 Lesson Learn。請用**引導式問答**，不要一次丟所有問題。

收集完畢後將內容存至 `input/notes/lessons.md`。

---

**開場：**

先從 `output/summary/` 或 `input/commits/`、`input/issues/` 中找線索，主動提示 user 可能有哪些 lesson：

「我從你的 commits 和 issues 裡看到一些可能有 lesson 的線索，例如：
- [列出 2-3 個觀察，例如：有幾個 hotfix commit、某個 issue 狀態反覆變更、某個 refactor 規模較大]

你想從這些開始，還是有其他你印象深刻的事？」

---

**每個 Lesson 的收集流程（重複 3 次）：**

每收集一個 lesson，依序問：

1. 「這個問題發生的情況是什麼？（背景、當時在做什麼）」

2. 「當下怎麼解決的？」

3. 「如果下次再遇到，你希望有什麼更好的做法？或是你已經開始做什麼改變？」

4. （可選）「這個 lesson 有沒有影響到團隊或其他人？」

收集完一個 lesson 後問：「還有其他想記錄的嗎？（已收集 N 個，template 需要 3 個）」

---

**收集完畢後：**

將內容整理成以下格式，存至 `input/notes/lessons.md`：

```markdown
# Lesson Learn 素材

## Lesson 1：[標題]
- **Describe issue:** [描述問題情境]
- **Solution:** [當下的解法]
- **Long-term solution:** [長期改善方向]

## Lesson 2：[標題]
- **Describe issue:**
- **Solution:**
- **Long-term solution:**

## Lesson 3：[標題]
- **Describe issue:**
- **Solution:**
- **Long-term solution:**
```

存檔後告訴 user：「已存至 input/notes/lessons.md，/generate-review-zh 時會自動讀取這份資料。」
