# map.json format

```json
{
  "title": "AWS 城市展示板",
  "subtitle": "撳城入面任何一件實物，展示板就會顯示佢嘅比喻、圖解、數字同考試重點。",
  "search": "One or two English sentences on what the page is, for artifact search.",
  "theme": {"name": "城市", "why": "why this world fits; read again when adding features"},
  "sources": ["what the content was built from"],
  "start": "ec2",
  "entries": {},
  "images": {},
  "diagrams": {},
  "layout": {"zones": [], "links": [], "extrasLabel": "同類（未畫）："}
}
```

`start` is the entry the board shows when the page opens on a wide screen.

## entries

Key = a short stable id (`ec2-spot`, `s3-glacier-flexible`). Fields:

| field | required | what |
|---|---|---|
| `n` | yes | the name as the exam writes it: `Spot Instances` |
| `p` |  | parent entry id (variants point to their main object); drives the breadcrumb and sibling chips |
| `c` |  | the type name: `Purchasing option`, `Storage class` |
| `a` | yes | the analogy, short: `執平貨臨記：空房拍賣，隨時被趕` (first clause becomes the tile caption) |
| `o` | yes | one-line explanation in the user's language |
| `e` |  | the same in English (shown in italics) |
| `pts` |  | 3–6 key points; `**bold**` or `<b>` for the words to remember |
| `num` |  | `[["~90%", "最高折扣"], ["2 分鐘", "中斷預警"]]`: numbers worth memorising |
| `kw` |  | `[["題目講…", "答 …"]]`: exam keyword → answer |
| `trap` |  | common wrong answers / confusions |
| `gap` |  | where the analogy misleads |
| `q` |  | `[["question", "answer with the reason"]]`: self-test, at least one per testable entry |

Write the content yourself from the material, paraphrased. Make `kw` and `q` scenario-shaped, the way exam questions
are ("公司要… 最平/最快/最少管理 …"), and give the reason in each answer, not only the letter.

## layout

`zones` is a list of nodes, drawn top to bottom. Two node kinds:

**Zone** (an area of the world):
```json
{"id": "region", "label": "Region · 城市", "note": "（例如 ap-east-1）", "entry": "region-az",
 "style": "dashed", "dir": "col", "basis": 560, "children": [ ...zones or districts... ]}
```
- `style`: `plain` (default, invisible), `dashed` (a big area such as a city/region), `box` (a card such as an AZ).
- `dir`: how children sit: `col` (stacked, default), `row` (side by side, wrapping; `basis` = min width px per child),
  `grid` (auto columns ≥430px), `spread` (one row spread to the edges, e.g. user in the middle, services either side),
  `center`.
- `entry`: makes the label clickable (opens that entry). `id` lets links point at the zone.

**District** (one main object and its variants):
```json
{"district": "ec2", "key": "ec2a", "label": "**EC2** · 員工工位",
 "groups": [{"h": "**Purchasing options** · 收費模式（點請人）",
             "items": [{"id": "ec2-spot", "label": "**Spot**\n執平貨，隨時被趕走"}, "ec2-reserved"]}],
 "extras": ["ec2-precision"], "compact": false}
```
- `label`: `**Name** · caption` or `**Name**\ncaption`; omitted → built from the entry.
- `groups`: variant families, each headed by its precise type name in English · 中文. Items are ids or
  `{id, label}`.
- `extras`: related entries without their own picture, shown as chips.
- `key`: needed only when the same entry appears twice (EC2 in two AZs).
- `compact`: picture above its groups instead of to the left (for `spread` rows).
- `static: true` with an id that is not an entry (e.g. `"user"`): decorative, not clickable; still needs an image.

**links**: `[["from", "to", "label"], ...]`, from/to = district keys or zone ids. Drawn as dashed arrows; keep to
the 6–10 relations that explain the system, labelled with what flows (`查地址`, `入城`, `mount target 攞貨`).

## diagrams

`diagrams[<entry id>]` = list of blocks drawn top to bottom at 560 px wide. See the docstring at the top of
`scripts/diagrams.py` for every block. Typical shapes:

```json
[
  {"title": "Spot 價格 vs 你出嘅 max price"},
  {"flow_h": ["市價升過 max price", "2 分鐘預警", "stop／terminate"], "colors": ["gray", "gray", "orange"]},
  {"bars": [["On-Demand", 0, "0%"], ["Reserved", 72, "72%"], ["Spot", 90, "90%"]], "hl": 2},
  {"table": [["", "CNAME", "Alias"], ["root domain", "唔得", "得"]], "widths": [200, 180, 180], "hl_rows": [1]}
]
```

Colours carry meaning across the whole map: orange = the answer to pick, blue = an amount, gray = a step or fact.
Table widths should add up to ≤ 560 (the board scales wider ones down a little, then scrolls).
