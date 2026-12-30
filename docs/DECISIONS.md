# 決策紀錄

## 2026-12-26：建立 fork 與首次上游審查

- 來源：[`kevintsai1202/immersive-web-skills`](https://github.com/kevintsai1202/immersive-web-skills)（MIT License，Copyright (c) 2026 Kevin Tsai）。
- 上游基線：分支 `main`，commit `d519fc274eeeea184e237dad7f85b6978e82f84e`（共 4 筆 commit，最後更新 2026-12-02），0 個 tag、0 個 release、0 個 PR（`--state all`）、0 個 issue（`--state all`）。
- 決策：完整保留上游 `skills/immersive-web-storytelling/` 與 `assets/` 不修改，先補齊 `repo-fleet-ops` 維護骨架、安全掃描紀錄、Windows 驗證閘門、依賴新鮮度與每週上游追蹤；本輪不將技能安裝到任何本機 AI 助理。

## 2026-12-26：README 翻轉且保留上游三語原檔

- `README.md` 改寫為繁體中文主入口（以上游 `README.zh-TW.md` 產品內容為基礎，補上 fork 說明、安裝對照與維護索引）；上游英文 `README.md` 移存為 `README.en.md` 並加上語言列與 fork 說明 blockquote。
- `README.zh-TW.md`、`README.zh-CN.md`、`README.ja.md` 維持上游原檔不修改，以降低未來上游同步多語文件的合併衝突，並保留簡中／日文檔原有的互連結構。
- 觸發條件：若上游調整語系檔命名或移除 `README.zh-TW.md`，同步時重新評估對應連結。

## 2026-12-26：CI 只跑 Windows

- 依維護者 2026-12-22 政策（只使用 Windows），全部 workflow（`ci.yml`、`codeql.yml`、`upstream-check.yml`、`dependency-freshness.yml`）統一使用 `windows-latest`，且全部 Action 以 40 碼 commit SHA 釘選。

## 2026-12-26：CodeQL 僅掃 Python

- 本 repo 可執行程式碼僅有 `tools/` 下的維護用 Python 腳本與測試；`skills/immersive-web-storytelling/` 全為 Markdown 文件（無 JS/TS/Python 原始碼），因此 `codeql.yml` 語言矩陣設為 `python`。
- 觸發條件：若上游未來在 `skills/` 新增 JS/TS 或其他語言腳本，同步時一併擴充 `codeql.yml` 的 `languages`。

## 2026-12-30：減少不必要的 Actions 執行

維護者有 fork 因為推送時執行太多流程而被 GitHub 停用 Actions。本 fork 改為：只改維護紀錄的推送不跑 CI，只改文件的推送不跑 CodeQL。PR、排程與手動執行不變，所以必過檢查不受影響。維護紀錄的連結由推送前的本機檢查把關。

**重審條件**：文件類修改弄壞檢查卻沒被發現時。
