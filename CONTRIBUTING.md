# 貢獻指南

歡迎能維持 Windows 相容性、文件一致性與低維護成本的小改動。

## 開始前

1. 先讀 [`AGENTS.md`](AGENTS.md)、[`FORK.md`](FORK.md) 與 [`README.md`](README.md)。
2. 確認問題在最新 `main` 仍可重現。
3. 產品技能內容的實質改動，優先考慮回報或回貢 [`kevintsai1202/immersive-web-skills`](https://github.com/kevintsai1202/immersive-web-skills)。
4. 不要附上任何 API key、token、`.env` 或未授權檔案。

## 本機開發

```powershell
pwsh -NoProfile -File tools\dev_check.ps1
```

詳細環境與 CI 對照見 [`docs/DEVELOPMENT.md`](docs/DEVELOPMENT.md)。

## 提交方式

本 fork 由單一維護者直接推 `main`，不開短期分支；改完須先通過上面的 Windows gate。

- 一次提交聚焦一個問題，提交訊息建議使用 Conventional Commits（`feat:`、`fix:`、`docs:`、`test:`、`chore:`）。
- 改動任何上游持有檔案時，同一個 commit 更新 [`docs/DIVERGENCE.md`](docs/DIVERGENCE.md)。
- Dependabot 與外部 fork 的變更走 Pull Request；合併前讀完整 diff 並確認 CI 全綠。
