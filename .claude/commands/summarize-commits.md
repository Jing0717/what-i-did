請讀取 `input/commits/` 下所有 YAML 檔案，綜合分析所有 projects 的 commits，整理重點並存至 `output/summary/commits.md`。

---

**評估標準：**

高價值（優先收錄）：
- 新功能、新系統、新 service
- 效能優化（有數字更好）
- 架構重構或技術債清理
- 跨團隊整合或協作
- 解決重大 bug 或事故
- 建立 CI/CD、自動化流程
- AI / 工具導入

低價值（略過）：
- 純文件更新（除非是重大 spec）
- 微小的 config 調整
- 版本號 bump、merge commit

---

**輸出格式（存至 `output/summary/commits.md`）：**

```markdown
# Commits 重點整理

## Tier 1 — 核心貢獻
適合放入 Top Contributions、Top Deliverables

- **[project]** `[date]` [工作內容]
  > 為什麼值得提：[說明業務或技術影響]

- ...

## Tier 2 — 補充佐證
適合放入 SOW、AI Usage、或作為 Lesson Learn 的佐證

- **[project]** `[date]` [工作內容]
  > 適合放在：[段落名稱]

- ...

---

## Review 主軸建議

[2-3 句話，說明基於以上 commits，這半年的工作主軸是什麼，
建議 Top Contributions 和 Deliverables 的方向]
```

---

產出後告訴 user：「已存至 output/summary/commits.md，可以直接編輯調整後作為各段落的素材。建議下一步：/collect-lessons 或 /collect-ai-usage。」
