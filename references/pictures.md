# Drawing the object pictures

Each picture is an inline SVG string stored in `map.json` → `images[<entry id>]` (the build turns it into a data
URI; the page cannot load images from the web). The map lives or dies on these being recognisable at 62×56 px.

## Rules

- `viewBox="0 0 120 100"`, no width/height attributes. Leave ~8 px margin.
- Flat fills, 3 px dark strokes (`#1c1b19`), round line joins. No gradients, filters, text-heavy drawings or emoji.
- One clear silhouette per object: a desk with a monitor, a warehouse with roll-up doors, a signpost, a balance
  scale, a stopwatch. Ask "could someone name this object from the thumbnail alone?"
- Variants of one object share its silhouette and change one feature: the contract papers differ by a stamp, the
  shelves by temperature colour, the vehicles by size. This is how the map shows "same thing, different version".
- Palette: warm neutrals (`#f1ede4`, `#e9e4da`), orange `#ff922b`/`#ffd8a8`, blue `#4dabf7`/`#d0ebff`, green
  `#40c057`/`#d3f9d8`, red `#fa5252`, a dark `#343a40`. Keep it consistent across the map: if blue means "network"
  in one picture, it means it everywhere.
- Pictures sit on a light tile in both light and dark mode, so dark strokes always read; don't invert for dark.
- Optional soft ground shadow: `<ellipse cx="60" cy="90" rx="38" ry="5" fill="#000" opacity=".08"/>`.
- Keep each under ~3 KB: a handful of shapes, not illustrations.

Entries without their own picture show their parent's picture (or a plain tile), so small extras that only appear
as chips don't need one.

## Example (warehouse = shared file storage)

```svg
<svg viewBox="0 0 120 100"><ellipse cx="60" cy="90" rx="44" ry="5" fill="#000" opacity=".08"/>
<path d="M14 40 L60 14 L106 40 V86 H14 Z" fill="#d3f9d8" stroke="#1c1b19" stroke-width="3" stroke-linejoin="round"/>
<rect x="26" y="50" width="20" height="36" fill="#f1ede4" stroke="#1c1b19" stroke-width="3"/>
<rect x="50" y="50" width="20" height="36" fill="#f1ede4" stroke="#1c1b19" stroke-width="3"/>
<rect x="74" y="50" width="20" height="36" fill="#f1ede4" stroke="#1c1b19" stroke-width="3"/>
<path d="M26 58h20M26 66h20M50 58h20M50 66h20M74 58h20M74 66h20" stroke="#1c1b19" stroke-width="2"/></svg>
```
