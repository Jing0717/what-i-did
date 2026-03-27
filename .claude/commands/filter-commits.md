請讀取 `input/commits/` 下所有 YAML 檔案，過濾掉低價值的 commits。

---

**低價值 commit 判斷標準：**
- 版本號 bump（`bump version`、`release v`、`chore: version`）
- 純 merge commit（`Merge branch`、`Merge pull request`）
- 單純 config / 環境調整（`update .env`、`fix config`、`update settings`）
- 純文件更新（`update README`、`update docs`、`fix typo`）
- CI/CD 微調（`fix ci`、`update pipeline`、`update Dockerfile` 等，除非有明顯架構意義）
- Revert commit（`revert:`）

**高價值 commit 保留標準：**
- feat / fix / refactor / perf 開頭
- 有業務邏輯、新功能、效能優化
- 跨 service 整合、API 變更
- 重大架構調整

---

**執行方式：**

1. 逐一掃描每個檔案的 commits
2. 列出建議刪除的清單，格式如下：

```
[CambrianPlatform__product-ai.yaml] 建議刪除 8 筆：
  - 2026-01-03 abc1234 "Merge branch 'main' into feature/xxx"
  - 2026-01-15 def5678 "bump version to 1.2.3"
  ...

[CambrianPlatform__tool_workflow_mcp.yaml] 建議刪除 3 筆：
  ...
```

3. 詢問 user：「確認刪除以上項目嗎？（可回覆 yes / 或指定保留哪些）」
4. 確認後直接修改對應的 YAML 檔案，更新 `total` 數量
5. 若某個 project 刪完後剩 0 筆 commits，提示 user 是否要整個刪除該檔案

---

完成後顯示：
```
過濾完成：
  共刪除 N 筆 commits
  剩餘 M 筆 commits 跨 K 個 projects

建議下一步：/summarize-monthly
```
