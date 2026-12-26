# 分岔登記表

本檔登記本 fork 對**上游持有檔案**的每一筆修改。新增的維護檔案（`AGENTS.md`、`FORK.md`、`NOTICE.md`、`tools/`、`docs/`、`.github/` 等）不算分岔，清單見 [`FORK.md`](../FORK.md)。

## 維護契約

**改動任何上游持有檔案，必須在同一個 commit 更新本表。** 這件事由 [`tools/check_divergence.py`](../tools/check_divergence.py) 把關，比對 `tools/upstream_baseline.json` 的 `reviewed_through` 至工作樹的所有異動。

| 上游檔案 | 上游原狀 | 本 fork 狀態 | 為什麼分岔 | 跟進上游時怎麼處理 |
| --- | --- | --- | --- | --- |
| `README.md` | 英文主頁：痛點、實戰案例、GIF／截圖、安裝與模組結構。 | 改寫為繁體中文主頁（以上游 `README.zh-TW.md` 產品內容為底，更新頂部語言列，補上 fork 說明、clone 安裝方式、Windows 維護閘門與文件索引）。 | 符合艦隊慣例：公開主入口採繁中為主，英文原文移存 `README.en.md`。 | 上游更新 `README.md` 時，將產品差異手動併入本檔對應段落並同步更新 `README.en.md`；不要整檔覆蓋以免遺失繁中主頁與維護索引。 |
| `README.en.md` | 不存在於此路徑（原本就是上游 `README.md`）。 | 新增英文鏡像，保留上游英文正文與圖表，僅更新頂部語言列、加上 fork 說明 blockquote，並更新目錄樹說明反映本 fork README 結構。 | 保留上游英文原文鏡像；`tools/check_divergence.py` 以 `RENAME_ALIASES` 將其對應至 `README.md`。 | 上游更新 `README.md` 時，將產品正文差異同步貼入本檔，保留語言列、fork 說明 blockquote 與目錄樹說明。 |
| `.gitignore` | 4 行標準忽略規則（`.DS_Store`、`Thumbs.db`、`node_modules/`、`*.log`）。 | 保留上游前 4 行，尾端追加 `# --- fork ---` 區塊，忽略 `.venv/`、`.pytest_cache/`、`.ruff_cache/`、`__pycache__/`、`*.py[cod]` 與兩份生成報告（`upstream-review-report.md`、`dependency-freshness-report.md`）。 | 避免本機維護虛擬環境、快取與檢查報告被誤提交。 | 上游新增忽略規則時合併在 `# --- fork ---` 之上；重複項可刪，保留 fork 區塊。 |
