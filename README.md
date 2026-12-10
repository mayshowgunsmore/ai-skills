# ai-skills

個人跨專案通用 Agent Skills 的公開正本（台灣繁體中文）。

## 目前收錄技能

- `skills/session-wrap-up/SKILL.md`：跨對話、跨 AI 的開工與收工交接流程（支援 GitHub 正本）。
- `skills/ui-color-styles/SKILL.md`：網站與介面配色風格指南。

## 共享技能雙向同步

`skills/session-wrap-up/` 與 `skills/ui-color-styles/` 與 `cmudstudy/cmud-study-skills` 透過 `tools/sync_shared_skills.py` 與 `tools/shared-skills.json` 進行 3-way hash 雙向同步（每日排程自動開 Sync PR，偵測到雙邊衝突時中止並提醒人工合併）。

## 本地檢查

```bash
python3 tools/ci/check_skills.py .
python3 tools/sync_shared_skills.py --check
```
