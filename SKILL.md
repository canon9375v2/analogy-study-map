---
name: analogy-study-map
description: "Turn study notes or an exam syllabus into an interactive analogy map: every concept is drawn as a real-world object (e.g. EC2 = a staff desk, EFS = a shared central warehouse), and clicking an object fills a display board with its analogy, diagrams, numbers to remember, exam keywords, traps and self-test questions. First analyses which analogy world fits best, asks where the material is (local path, web resource or upload), and can add new features to a map built earlier. Use it whenever someone wants to study with analogies or object pictures, memorise many services or concepts and how they relate, asks to draw every feature, wants click-to-see-details, wants to ace an exam with a visual overview, or wants to add something to an existing city map or display board, even if they never say map or artifact."
---

# Analogy study map

The result is one web page: on the left a map where every concept is a drawn real-world object, laid out so the
relationships show (who calls whom, what sits inside what); on the right a display board that fills in when an
object is clicked. The point is that a learner sees the whole subject on one screen without it turning into a wall
of text: the map stays clean, and depth lives on the board.

Reply in the user's language and register, and write the map and board text in it too, keeping technical terms in
English (`Spot Instances`, `storage class`) as they appear in the exam. For a map that is not in English, set `lang`
and `labels` in map.json so the board's headings match (see `references/map-format.md`).

## Pick the mode first

- **New map**: the user wants a subject turned into a map. Follow steps 1–6.
- **Add features**: the user mentions an existing map (an artifact link, "the city map from last time", "add Lambda to it").
  Go to "Adding features" below.

## 1. Ask where the material is

Ask with AskUserQuestion before reading anything, unless the message already says (a pasted path or URL, an
attached file):

- **Local path**: a PDF, Markdown folder, Obsidian notes. Read PDFs in page ranges; skim the table of contents
  first so you know which sections matter.
- **Web resource**: an exam guide, official docs page, course syllabus URL. Fetch the pages; prefer the official
  exam guide for the scope.
- **Upload**: they attach files in chat.
- **No material**: build from your own knowledge of the official syllabus, and say that is what you did.

Also ask, in the same question set, the goal if it is unclear (which exam, how deep). Material marked as
copyrighted course notes is for understanding only: paraphrase it, never copy sentences or tables from it into the
page.

## 2. Inventory the concepts and their relations

Before choosing any analogy, list what must be on the map. Write `inventory` notes (in your working folder, not in
chat) with:

- every concept that the exam tests, grouped by parent (service → its types/options/features);
- the relations between them: *sends traffic to*, *runs inside*, *stores for*, *protects*, *is a cheaper/slower
  variant of*, *replaces*;
- the numbers and limits worth memorising, and the classic "question says X → answer Y" pairs.

Each concept needs a precise name for the thing it is (`storage class`, `routing policy`, `purchasing option`),
because those words are what the exam uses; show that type name on the map as the group heading.

## 3. Analyse which analogy fits, then let the user choose

Read `references/analogy.md`. Score two or three candidate worlds against the inventory: whether every relation has a
physical counterpart, whether the variants can be the *same object in different versions* (contracts, shelves,
vehicle classes), whether scale and cost read naturally, and how familiar the world is to this user. Show the user a
short comparison: per candidate, a 6–8 row mapping of key concepts and the one place the analogy breaks. Recommend
one and ask with AskUserQuestion (recommended option first). Skip the question only if the user already named the
world ("draw it as a city", "use a kitchen analogy").

Keep the chosen world consistent: every object belongs to it, no two concepts share an object, and where the analogy
misleads, the entry's `gap` field says so plainly. A wrong intuition costs marks.

## 4. Write map.json

Read `references/map-format.md` for the full format. Work in a project folder the user keeps:
`<working directory>/study-maps/<subject-slug>/` (create it). The file holds:

- `entries`: one per concept, with analogy, one-line explanation (+ English line), points, numbers, exam keywords,
  traps, self-test questions with answers. This is where full marks are won: every entry that the exam can test
  gets `kw`, `trap` and at least one `q`. The build script lists the gaps.
- `images`: one SVG picture per main object and per variant. Read `references/pictures.md` before drawing.
- `diagrams`: a diagram for every entry where a picture explains better than words (flows, comparisons, tiers,
  limits). Written as simple blocks (`flow_h`, `table`, `bars` …); the script lays them out.
- `layout`: zones (areas of the world) holding districts (a main object plus its variant groups), and dashed `links`
  between objects for the relations from step 2.

For a large subject, write entries in batches by area and build after each batch, so mistakes surface early.

## 5. Build and check

```bash
python3 <skill-dir>/scripts/build_map.py <project>/map.json <project>/site
```

It writes `site/index.html` and a copy of `map.json`, and prints counts, missing pictures, content gaps and errors.
Fix every ERROR; fill the gaps that matter for the exam. Then look at it: serve `site/` with a local server through
the browser preview (a `.claude/launch.json` entry running `python3 -m http.server <port> --directory <site>`;
`file://` pages cannot be driven) and check at about 1400px and at mobile width that the top rows don't wrap
badly, links don't cross labels, the board opens, and diagrams fit. Remove the temporary launch.json afterwards if
you created it.

## 6. Publish

Read the artifact `guide` (topic `pages`) once per session, then publish both files with `publish_files`:
`index.html` and `map.json` from `site/`, a title such as "<Subject> City Map", icon `map`. Keeping `map.json` in the
artifact means a later session can add features even if the local folder is gone. Give the user the link, say what
the map covers and what it doesn't, and list content gaps you left.

## Adding features

1. Find the map's source: the local `study-maps/<slug>/map.json`, or the artifact's own `map.json`
   (`list_files` / `read_file` on its slug). If neither exists (an old page), rebuild `map.json` from the page's
   embedded data before changing anything.
2. Read the theme recorded in `map.json` (`theme`) and the existing objects, so the new feature joins the same
   world: decide whether it is a new variant of an existing object (a new item in a group), a new object in an
   existing zone (a new district), or a new area (a new zone). Tell the user in one line where it will go and why
   that object fits, e.g. "Lambda → a gig worker on call, placed in the AZ zone next to the EC2 staff desks".
3. Write `new.json` (entries, images, diagrams, placement, links) and merge it:
   ```bash
   python3 <skill-dir>/scripts/add_feature.py <map.json> new.json      # --replace to correct an existing entry
   ```
4. Rebuild, check in the browser, and republish to the **same** artifact slug (`publish_files` with `slug` and
   `base_version` from `get_artifact`), both files. Also update the local copy.

## Bundled files

- `scripts/build_map.py`: map.json → page; validates the map.
- `scripts/diagrams.py`: lays out diagram blocks (used by the build; read its docstring for block types).
- `scripts/add_feature.py`: merges new features into map.json.
- `assets/page.tpl.html`: the page (map, links, board, diagram renderer, light/dark, mobile bottom sheet).
- `references/analogy.md`, `references/map-format.md`, `references/pictures.md`.
