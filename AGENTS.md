# AGENTS.md

給 AI 代理的工作指引。先讀 [`README.md`](README.md)，再讀 [`FORK.md`](FORK.md)。

## 定位

[`kevintsai1202/immersive-web-skills`](https://github.com/kevintsai1202/immersive-web-skills)（MIT License，Copyright (c) 2026 Kevin Tsai）的 Windows 維護 fork。產品本體是 `skills/immersive-web-storytelling/` 下的 Markdown Agent Skill 與參考模組，內容以上游為準；`tools/`、`docs/`、`.github/` 是本 fork 加的維護設定。

## 硬性邊界

- **PR、push、release 一律指向 `SanHsien/immersive-web-skills`。** `upstream` 只讀。回貢上游需要維護者在當次對話明確同意。
- **不要改寫上游產品技能檔。** `skills/immersive-web-storytelling/`、`assets/`、`README.zh-TW.md`、`README.zh-CN.md`、`README.ja.md` 維持上游原檔，除非有已記錄的 fork 修正。
- 保留 `LICENSE`、`NOTICE.md` 與原作者 Kevin Tsai 的署名。
- 不提交 API key、token、`.env` 或任何憑證。
- 只維護 Windows；CI 與維護閘門皆在 Windows 執行。
- 不 force-push `main`，不刪 `upstream` remote。
- 不新增 `CLAUDE.md` 或 `GEMINI.md`；本檔是唯一專案指令檔。

## 做事方式

- 小步修改、閘門綠了才提交，直接推 `main`；Dependabot 與外部變更走 PR。
- `SKILL.md` 本文（不含 frontmatter）須小於 24,000 位元組（Antigravity 上限）。`tools/tests/test_skills.py` 會檢查。
- 改動任何上游持有檔案時，必須在同一個 commit 更新 [`docs/DIVERGENCE.md`](docs/DIVERGENCE.md)（由 `tools/check_divergence.py` 把關）。
- 採用或略過上游變更時，在 [`docs/DECISIONS.md`](docs/DECISIONS.md) 寫下理由與觸發條件，驗證後才更新 `tools/upstream_baseline.json`。
- [`ROADMAP.md`](ROADMAP.md) 是後續工作的單一真相源，做完的列在同一個 commit 刪掉。
- 兩支正本工具（`tools/check_upstream_updates.py`、`tools/check_dependency_freshness.py`）禁止在本 fork 就地修改，要改請回 `repo-fleet-ops` 改正本後重新同步。

## 驗證

```powershell
pwsh -NoProfile -File tools\dev_check.ps1
```

## 依賴新鮮度

`Dependency freshness` 變紅時只有兩種誠實出口：在宣告那一行加 `# freshness-hold: <理由>`，或在 `.github/dependency-deferrals.json` 寫 `deferredLatest` 與 `reason`。不要為了變綠而調高宣告下限。
