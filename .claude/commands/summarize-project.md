請讀取 `input/commits/` 下對應 "$ARGUMENTS" 的 JSON 檔案（檔名包含 project 名稱，`/` 會被替換成 `__`）。

如果 $ARGUMENTS 為空，請列出所有已載入的 projects 並請 user 指定。

分析該 project 的所有 commits，產出以下格式的摘要：

---

## Project 摘要：[project 名稱]

**期間**：[since] ~ [until]（共 [N] 筆 commits）

### 主要工作分類

依照工作性質分類（例如：新功能、Bug Fix、重構、基礎建設、文件），每類列出代表性的 commits：

**[類別名稱]**（N 筆）
- [日期] [commit message]（如有值得補充的細節請加上）

### 值得關注的亮點

列出 3-5 筆最有代表性或影響力的 commits，說明為什麼值得在 performance review 中提及。

---

分析時請注意：
- 從 commit message 推斷工作的技術複雜度和業務影響
- 注意有沒有跨 service 的整合、架構改動、效能優化等高價值工作
- 如果 commit message 太簡略，請根據上下文合理推斷
