# Claude Skills

一套自己寫嘅 [Claude](https://claude.ai) skills，大部分用中文寫，教 Claude 用固定流程做事。
*A small set of Claude skills, written mostly in Chinese.*

| Skill | 做咩 *What it does* |
|---|---|
| [`analogy-study-map`](skills/analogy-study-map) | 將讀書筆記變成「比喻實物圖 + 展示板」互動網頁：每個概念係一件實物，撳落去右邊展示板就顯示比喻、圖解、數字、考試關鍵字、陷阱同自測題。會先分析用咩比喻最貼，問資料來源（本機路徑／網址／上載），亦可以喺已有嘅圖加新 feature。<br>*Turns study notes into a clickable analogy map with a detail board.* |
| [`spec`](skills/spec) | 一問一答，將模糊嘅產品點子變成 `SPEC.md`。<br>*Turns a vague idea into a clear spec before coding.* |
| [`bug`](skills/bug) | 有系統咁調試：重現 → 假設 → 驗證 → 先至改。<br>*Structured debugging: reproduce, hypothesise, verify, then fix.* |
| [`ship-check`](skills/ship-check) | 上線／交付前嘅檢查清單。<br>*Pre-ship checklist before committing, deploying or sharing.* |

## 安裝 *Install*

**Claude Code**

```bash
git clone https://github.com/canon9375v2/claude-skills.git
cp -R claude-skills/skills/* ~/.claude/skills/
```

只要某一個就淨係 copy 嗰個資料夾。*Copy only the folders you want.*

**claude.ai / Claude app**：喺 [Releases](https://github.com/canon9375v2/claude-skills/releases) 下載 `.skill` 檔，再喺 Settings → Capabilities → Skills 上載；或者將個 skill 資料夾 zip 起再上載。
*Download a `.skill` file from Releases (or zip a skill folder) and upload it under Settings → Capabilities → Skills.*

## `analogy-study-map` 需要 *Requirements*

- Python 3（只用標準庫 *standard library only*）
- 發佈網頁用 Claude 嘅 artifact 工具；冇都可以喺本機開 `site/index.html`。
  *Publishing uses Claude's artifact tools; without them, open the built `site/index.html` locally.*

## License

MIT
