# ai-skills

個人跨專案通用 Agent Skills 的公開正本（台灣繁體中文）。

## 目前收錄技能

- `skills/session-wrap-up/SKILL.md`：跨對話、跨 AI 的開工與收工交接流程（支援 GitHub 正本）。
- `skills/ui-color-styles/SKILL.md`：網站與介面配色風格指南。

## 共享技能雙向同步

`skills/session-wrap-up/` 與 `skills/ui-color-styles/` 與 `cmudstudy/cmud-study-skills` 透過 `tools/sync_shared_skills.py` 與 `tools/shared-skills.json` 每日自動雙向同步：對方有較新版本就直接推上 `main`；兩邊都改過時，以最後修改時間較新的那版為準（被蓋掉的版本留在 git 歷史，commit 訊息有寫怎麼找回）。

## 本地檢查

```bash
python3 tools/ci/check_skills.py .
python3 tools/sync_shared_skills.py --check
```
