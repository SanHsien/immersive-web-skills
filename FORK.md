# Fork 維護說明

本 repo fork 自 [`kevintsai1202/immersive-web-skills`](https://github.com/kevintsai1202/immersive-web-skills)，沿用 MIT License 與完整 Git 歷史。起點是 2026-12-26 的 `d519fc274e`。

## 為什麼維護

- 保留上游持續更新的沉浸式電影級捲動敘事網頁技能與參考模組。
- 提供符合艦隊慣例的繁體中文主入口、Windows 一鍵維護閘門、連結與分岔檢查、依賴新鮮度與每週上游追蹤。
- 回貢判準：修的是上游的 bug 就回報／回貢；這裡獨創的維護文件與 Windows 骨架留在這裡。回貢前必須在當次對話取得維護者明確同意。

## 與上游的差異

| 位置 | 差異 |
| --- | --- |
| `README.md` | 改寫為繁體中文主檔（以上游 `README.zh-TW.md` 產品內容為底，加 fork 說明、安裝對照與維護索引） |
| `README.en.md` | 新增英文鏡像（上游原 `README.md` 正文，更新語言列並加 fork 說明 blockquote） |
| `.gitignore` | 保留上游 4 行，尾端新增 `# --- fork ---` 忽略維護暫存與報告 |
| `README.zh-TW.md`、`README.zh-CN.md`、`README.ja.md` | **保持上游原檔不修改**，降低日後同步衝突並維持既有語系連結完整 |
| `AGENTS.md`、`FORK.md`、`NOTICE.md`、`CONTRIBUTING.md`、`SECURITY.md`、`REVIEW.md`、`ROADMAP.md`、`docs/`、`tools/`、`.github/`、`.cursor/`、`.gitattributes`、`requirements-dev.txt` | 本 fork 新增的治理、文件、正本檢查器、測試與 CI |

逐檔分岔登記見 [`docs/DIVERGENCE.md`](docs/DIVERGENCE.md)；決策理由見 [`docs/DECISIONS.md`](docs/DECISIONS.md)。

## 遠端與分支

- `origin/main`：`SanHsien/immersive-web-skills`，唯一長期分支。
- `upstream/main`：`kevintsai1202/immersive-web-skills`，只讀（push URL 設為 `DISABLED`）。
- 同步方式見 [`docs/UPSTREAM.md`](docs/UPSTREAM.md)。
- 版本保留：fork 只保留版本號最高的 tag 與最新 release（目前無 release 與 tag）。

## 換一台電腦怎麼開發

```powershell
git clone https://github.com/SanHsien/immersive-web-skills.git
cd immersive-web-skills
gh repo set-default SanHsien/immersive-web-skills
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements-dev.txt
pwsh -NoProfile -File tools\dev_check.ps1
```

## 審查紀錄

首次審查見 [`REVIEW.md`](REVIEW.md)。
