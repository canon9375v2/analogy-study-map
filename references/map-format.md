# map.json format

```json
{
  "title": "AWS City Map",
  "subtitle": "Click any object in the city to see its analogy, diagrams, numbers and exam points.",
  "search": "One or two English sentences on what the page is, for artifact search.",
  "theme": {"name": "City", "why": "why this world fits; read again when adding features"},
  "sources": ["what the content was built from"],
  "start": "ec2",
  "lang": "en",
  "labels": {},
  "entries": {},
  "images": {},
  "diagrams": {},
  "layout": {"zones": [], "links": [], "extrasLabel": "Same family (not drawn): "}
}
```

`lang` (default `en`) is the page's language tag. `labels` overrides the board's fixed text for a map written in
another language; any key left out keeps its English default: `close`, `empty`, `extras`, `diagram`, `numbers`,
`points`, `keywords`, `traps`, `gap`, `selftest`, `siblings`, `children`. Example:
`{"lang": "es", "labels": {"diagram": "Diagrama", "traps": "Trampas", "selftest": "Autoevaluación"}}`.

`start` is the entry the board shows when the page opens on a wide screen.

## entries

Key = a short stable id (`ec2-spot`, `s3-glacier-flexible`). Fields:

| field | required | what |
|---|---|---|
| `n` | yes | the name as the exam writes it: `Spot Instances` |
| `p` |  | parent entry id (variants point to their main object); drives the breadcrumb and sibling chips |
| `c` |  | the type name: `Purchasing option`, `Storage class` |
| `a` | yes | the analogy, short: `Bargain temp worker: bids on empty rooms, can be evicted anytime` (first clause becomes the tile caption) |
| `o` | yes | one-line explanation in the user's language |
| `e` |  | the same in English (shown in italics) |
| `pts` |  | 3–6 key points; `**bold**` or `<b>` for the words to remember |
| `num` |  | `[["~90%", "max discount"], ["2 min", "interruption notice"]]`: numbers worth memorising |
| `kw` |  | `[["question says…", "answer …"]]`: exam keyword → answer |
| `trap` |  | common wrong answers / confusions |
| `gap` |  | where the analogy misleads |
| `q` |  | `[["question", "answer with the reason"]]`: self-test, at least one per testable entry |

Write the content yourself from the material, paraphrased. Make `kw` and `q` scenario-shaped, the way exam questions
are ("a company needs… cheapest / fastest / least management …"), and give the reason in each answer, not only the letter.

## layout

`zones` is a list of nodes, drawn top to bottom. Two node kinds:

**Zone** (an area of the world):
```json
{"id": "region", "label": "Region · the city", "note": "(e.g. us-east-1)", "entry": "region-az",
 "style": "dashed", "dir": "col", "basis": 560, "children": [ ...zones or districts... ]}
```
- `style`: `plain` (default, invisible), `dashed` (a big area such as a city/region), `box` (a card such as an AZ).
- `dir`: how children sit: `col` (stacked, default), `row` (side by side, wrapping; `basis` = min width px per child),
  `grid` (auto columns ≥430px), `spread` (one row spread to the edges, e.g. user in the middle, services either side),
  `center`.
- `entry`: makes the label clickable (opens that entry). `id` lets links point at the zone.

**District** (one main object and its variants):
```json
{"district": "ec2", "key": "ec2a", "label": "**EC2** · staff desks",
 "groups": [{"h": "**Purchasing options** · how staff are hired",
             "items": [{"id": "ec2-spot", "label": "**Spot**\nbargain temp, can be sent home anytime"}, "ec2-reserved"]}],
 "extras": ["ec2-precision"], "compact": false}
```
- `label`: `**Name** · caption` or `**Name**\ncaption`; omitted → built from the entry.
- `groups`: variant families, each headed by its precise type name in English, optionally followed by `· a short gloss in the map's language`. Items are ids or
  `{id, label}`.
- `extras`: related entries without their own picture, shown as chips.
- `key`: needed only when the same entry appears twice (EC2 in two AZs).
- `compact`: picture above its groups instead of to the left (for `spread` rows).
- `static: true` with an id that is not an entry (e.g. `"user"`): decorative, not clickable; still needs an image.

**links**: `[["from", "to", "label"], ...]`, from/to = district keys or zone ids. Drawn as dashed arrows; keep to
the 6–10 relations that explain the system, labelled with what flows (`looks up address`, `enters city`, `fetches via mount target`).

## diagrams

`diagrams[<entry id>]` = list of blocks drawn top to bottom at 560 px wide. See the docstring at the top of
`scripts/diagrams.py` for every block. Typical shapes:

```json
[
  {"title": "Spot price vs your max price"},
  {"flow_h": ["market price passes max price", "2-minute notice", "stop / terminate"], "colors": ["gray", "gray", "orange"]},
  {"bars": [["On-Demand", 0, "0%"], ["Reserved", 72, "72%"], ["Spot", 90, "90%"]], "hl": 2},
  {"table": [["", "CNAME", "Alias"], ["root domain", "no", "yes"]], "widths": [200, 180, 180], "hl_rows": [1]}
]
```

Colours carry meaning across the whole map: orange = the answer to pick, blue = an amount, gray = a step or fact.
Table widths should add up to ≤ 560 (the board scales wider ones down a little, then scrolls).
