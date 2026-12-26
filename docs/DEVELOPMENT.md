# 開發環境

Windows 11、PowerShell 7、Python 3.11 以上（正本 `tools/check_dependency_freshness.py` 使用標準函式庫 `tomllib`）。本 repo 不含 Node.js 套件或可執行產品腳本，所有維護檢查皆在 Windows 執行。

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements-dev.txt
pwsh -NoProfile -File tools\dev_check.ps1
```

## `tools\dev_check.ps1` 執行步驟

1. `python -m compileall -q tools`：驗證維護工具語法可編譯。
2. `python -m ruff check --select E9,F --target-version py311 tools`：語法與未定義／未使用符號檢查。
3. `python -m pytest -c tools/pytest.ini tools/tests`：離線合約測試（技能結構與大小、連結檢查、維護文件與 workflow 規範、分岔檢查、依賴新鮮度解析）。
4. `python tools\check_links.py`：驗證維護文件、技能 `SKILL.md` 與 `references/*.md` 內相對連結與圖片路徑。
5. `python tools\check_divergence.py`：驗證 `docs/DIVERGENCE.md` 與 `reviewed_through` 以來改動的上游檔案完全一致。

## GitHub Actions 對照

| 工作流程 | 觸發時機 | 內容 |
| --- | --- | --- |
| `CI` | 每次 `push`／`pull_request`（`main`）與手動 | Windows × Python `3.11`／`3.14` 執行 `tools/dev_check.ps1`（`fetch-depth: 0` 以支援分岔比對） |
| `CodeQL` | 每次 `push`／`pull_request`（`main`）、每週一排程與手動 | Windows 上對 `python` 執行 `security-extended` 靜態安全掃描 |
| `Upstream check` | 每週一排程、相關維護檔變更與手動 | 執行正本 `tools/check_upstream_updates.py --strict` |
| `Dependency freshness` | 每月 1 日排程、相關依賴檔變更與手動 | 執行正本 `tools/check_dependency_freshness.py` 並附加 open Dependabot PR 狀態 |
