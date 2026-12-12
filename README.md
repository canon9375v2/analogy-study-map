# analogy-study-map

A [Claude](https://claude.ai) skill that turns study notes or an exam syllabus into one interactive page: an
**analogy map** where every concept is a drawn real-world object, plus a **display board** that shows the details of
whatever you click.

For example, in an AWS "city" map, EC2 is a staff desk, EBS is the desk's own drawer, EFS is a shared central
warehouse, and Route 53 is the city's phone book. Clicking an object shows on the board:

- the analogy and a one-line explanation
- diagrams (flows, comparisons, tiers)
- numbers to remember
- exam keywords → the answer to pick
- traps, and where the analogy breaks
- self-test questions with answers

## What the skill does

1. **Asks where the material is**: a local path (PDF, Markdown, notes), a web resource, an upload, or no material
   (it uses the official syllabus).
2. **Analyses which analogy fits** before drawing: it scores two or three worlds (city, kitchen, hospital, airport…)
   against the subject's relations, shows how each maps and where each breaks, and lets you choose.
3. **Builds the page** from a single `map.json` and checks it for gaps (entries with no traps, keywords or
   self-test questions).
4. **Adds features later**: new concepts join the same world as a new variant, a new object, or a new area.

## Install

**Claude Code**

```bash
git clone https://github.com/canon9375v2/analogy-study-map.git ~/.claude/skills/analogy-study-map
```

**claude.ai / Claude app**: download `analogy-study-map.skill` from
[Releases](https://github.com/canon9375v2/analogy-study-map/releases) and upload it under
Settings → Capabilities → Skills.

Then ask something like *"Turn my AWS notes into an analogy map I can click through"* or
*"Add Lambda to my city map"*.

## Files

| Path | Purpose |
|---|---|
| `SKILL.md` | The workflow Claude follows |
| `references/analogy.md` | How to pick and score an analogy world |
| `references/map-format.md` | The `map.json` format |
| `references/pictures.md` | Rules for the object pictures (SVG) |
| `scripts/build_map.py` | `map.json` → `index.html`, with validation and gap report |
| `scripts/add_feature.py` | Merges new features into an existing `map.json` |
| `scripts/diagrams.py` | Lays out diagram blocks |
| `assets/page.tpl.html` | The page template (map, links, board, light/dark, mobile bottom sheet) |

## Requirements

- Python 3 (standard library only)
- Publishing uses Claude's artifact tools; without them, open the built `site/index.html` locally.
- The page UI is in English by default; set `lang` and `labels` in `map.json` for other languages.

## License

MIT
