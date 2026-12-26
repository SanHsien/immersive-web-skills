# 路線圖

> 本 repo 後續工作的單一真相源。做完一項，就在同一個 commit 刪掉那一列；新工作只加在這裡。

## 現況

`kevintsai1202/immersive-web-skills`（MIT）的 Windows 維護 fork，2026-12-26 建立。上游審到 `d519fc274e`、PR #0、issue #0；無 tag、無 release、未安裝到任何 AI 助理。

## 近期：可以直接動手

| 項目 | 為什麼 | 驗收方式 | 建議執行者 | 證據 |
| --- | --- | --- | --- | --- |
| 無 | 建立輪維護設定、安全掃描與 CI 已規劃完成，目前無已確認的待修項目 | 開工前重查 `gh pr list --repo SanHsien/immersive-web-skills`、安全告警與 Actions 狀態 | 維護者 | [`REVIEW.md`](REVIEW.md)、[`docs/DECISIONS.md`](docs/DECISIONS.md) |

## 中期：等條件成立再做

| 項目 | 觸發條件 | 驗收方式 | 建議執行者 | 證據 |
| --- | --- | --- | --- | --- |
| 增量審查上游變更 | 上游出現超過 `tools/upstream_baseline.json` 水位的新 commit、PR 或 issue，或 `Upstream check` 變紅 | 依 [`docs/UPSTREAM.md`](docs/UPSTREAM.md) 跑 `python tools/check_upstream_updates.py --strict`，逐筆讀 diff、完成安全掃描與裁決後更新水位 | Codex | `tools/upstream_baseline.json`、[`docs/UPSTREAM.md`](docs/UPSTREAM.md) |
| 重審依賴新鮮度 | `Dependency freshness` 顯示套件或 GitHub Actions 有新版本 | 檢視 release notes，以新版通過 `pwsh -NoProfile -File tools/dev_check.ps1`；維持相容下限並記錄採用或延後原因 | Claude Sonnet | `requirements-dev.txt`、`.github/dependency-deferrals.json` |
| 實機驗證技能產出網頁 | 維護者決定將此技能安裝至 AI 助理並用於實際產品頁 | 搭配 `greensock/gsap-skills` 實測產出頁面，於 `1440×900`、`1366×768`、`390×844` 與 `prefers-reduced-motion` 四種狀態驗證無裁切與無障礙可讀 | 維護者 | [`REVIEW.md`](REVIEW.md) |

## 刻意不做

| 不做什麼 | 理由 | 什麼情況下重新考慮 |
| --- | --- | --- |
| 自動安裝技能至本機 AI 助理或代裝 `greensock/gsap-skills` | 本輪僅要求 fork 並補足架構，不擅自修改本機技能環境 | 維護者明確要求安裝並使用此技能時 |
| 修改上游產品 `skills/`、`README.zh-TW.md`、`README.zh-CN.md`、`README.ja.md` | 減少日後上游同步衝突，保留原作者與既有語系連結 | 上游出現明確安全問題或 Windows 無法使用的缺陷時 |

## 維護方式

`Upstream check` 每週一自動檢查，`Dependency freshness` 每月 1 日自動檢查；紅燈時依 [`docs/UPSTREAM.md`](docs/UPSTREAM.md) 或 [`AGENTS.md`](AGENTS.md) 處理。Dependabot 只開 PR，讀完完整 diff 且 CI 全綠後再合併。
