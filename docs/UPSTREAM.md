# 上游維護

- `origin`：`https://github.com/SanHsien/immersive-web-skills.git`
- `upstream`：`https://github.com/kevintsai1202/immersive-web-skills.git`（只讀，追蹤 `main`）

```powershell
git remote add upstream https://github.com/kevintsai1202/immersive-web-skills.git
git remote set-url --push upstream DISABLED
git fetch upstream main
python tools\check_upstream_updates.py --strict
```

有未審查的提交、PR 或 issue 時指令回傳非零（`1`），檢查本身沒做完回 `2`；每週一的 `Upstream check` 也會變紅。

## 審查步驟

1. 讀 commit、PR（`--state all`）與 issue（`--state all`）的實際差異，不只看標題。
2. 若有上游 PR，取目前 head SHA 並檢查是否有隱藏內容，避免 force-push 夾帶程式碼。
3. 新增或改動的技能文件與腳本先過安全掃描（`verify_agent_skill_pack_safety.py` 與 `skillspector`），再人工讀完。
4. 整批同步用 `git merge upstream/main`；只採部分修正時用 `git cherry-pick -x`，保留原作者署名。
5. 若改動了任何上游持有檔案，同步更新 [`DIVERGENCE.md`](DIVERGENCE.md)。
6. 跑 `pwsh -NoProfile -File tools\dev_check.ps1`，在 [`DECISIONS.md`](DECISIONS.md) 寫下採用或略過的理由與觸發條件。
7. 驗證通過後才更新 `tools/upstream_baseline.json`（它代表「已審查」，不代表「全部合併」）。

上游英文說明在 [`README.en.md`](../README.en.md)；上游更新 `README.md` 時，把產品差異同步到 `README.en.md` 並評估繁中主檔 `README.md` 是否跟著調整。上游三語原檔（`README.zh-TW.md`、`README.zh-CN.md`、`README.ja.md`）維持原狀以便合併。
