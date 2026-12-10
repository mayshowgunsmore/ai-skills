# AGENTS.md — ai-skills（個人公開技能正本）

本 repo（`mayshowgunsmore/ai-skills`）是個人跨專案通用 **Agent Skills 的公開正本**。全站預設使用台灣繁體中文，專有名詞可在後方以括號附英文。

## 做什麼工作，讀哪個技能

| 工作 | 技能入口 |
|---|---|
| 收工、開工與交接紀錄 | `skills/session-wrap-up/SKILL.md` |
| 決定網站或介面配色風格 | `skills/ui-color-styles/SKILL.md` |

（未來新增的通用技能，如互動式旅遊網站技能，建好後一併放入 `skills/<技能名>/` 並登記於此表。）

## 開發與維護規則

1. **公開 repo 不放私人內容**：不可放入個人行程個資、訂房編號、交接紀錄、`docs/`、`private-skills/`、任何密碼／token、私人聯絡信箱或私人 repo 名稱。
2. **共享技能雙向同步**：`skills/session-wrap-up/` 與 `skills/ui-color-styles/` 與 `cmudstudy/cmud-study-skills` 採 3-way hash 雙向同步（清單在 `tools/shared-skills.json`，腳本在 `tools/sync_shared_skills.py`）。
   - 修改這兩支技能前，先確認沒有未合併的 Sync PR，避免雙邊衝突。
   - 內容保持通用，不寫死特定組織或私人路徑。
   - 合併進 `main` 後，另一邊可由每日排程、GitHub Actions 手動觸發或本機跑 `python3 tools/sync_shared_skills.py --apply` 開 Sync PR 同步。
3. **推送前先檢查**：在本機執行 `python3 tools/ci/check_skills.py .`，全數通過再推送。不要 `push --force` main、不要刪 main。
4. **PR 與合併流程**：一般修改（微調規則、修 bug、更新單一技能）走「開分支 → 本機通過 `check_skills.py` → 開 PR → 待 GitHub Actions 全數通過後，以 squash 合併進 `main` 並刪除分支」；大型架構重寫先保留 PR 待使用者審核後再合併。
5. **搭配私人總部使用時**：同步清單、成品網站 repo 與各專案交接路徑以個人私人總部的 `AGENTS.md` 與 `private-skills/github-sync/SKILL.md` 為準。
