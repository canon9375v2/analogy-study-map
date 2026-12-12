#!/usr/bin/env python3
"""Merge new features into an existing map.json without touching what is already there.

usage: add_feature.py <map.json> <new.json> [--replace]
new.json:
{
  "entries":  {"id": {...entry...}},          required
  "images":   {"id": "<svg ...>"},            optional
  "diagrams": {"id": [blocks]},               optional
  "place": [                                  where each new thing goes on the map
    {"id": "x", "into": "<district key>", "group": "<heading text, or its index>", "label": "**X**\\nshort"},
    {"id": "x", "into": "<district key>", "new_group": "**Precise type name**"},
    {"id": "x", "extra_of": "<district key>"},
    {"district": {...district node...}, "zone": "<zone id>", "after": "<district key or omit for end>"},
    {"zone_node": {...zone node...}, "zone": "<parent zone id, or omit for top level>"}
  ],
  "links": [["from", "to", "label"]]
}
An id that already exists is refused unless --replace is given (then its entry/image/diagram are overwritten,
which is how an existing feature gets corrected). Writes map.json in place and keeps map.json.bak.
"""
import json, shutil, sys


def districts(node, out):
    if 'district' in node:
        out[node.get('key') or node['district']] = node
    for k in node.get('children', []):
        districts(k, out)


def zones(node, out):
    if 'district' not in node and node.get('id'):
        out[node['id']] = node
    for k in node.get('children', []):
        if 'district' not in k:
            zones(k, out)


def main(path, new_path, replace):
    M = json.load(open(path, encoding='utf-8'))
    N = json.load(open(new_path, encoding='utf-8'))
    L = M['layout']
    D, Z = {}, {}
    for z in L['zones']:
        districts(z, D)
        zones(z, Z)

    clash = [i for i in N['entries'] if i in M['entries']]
    if clash and not replace:
        sys.exit(f'already in the map: {", ".join(clash)} (pass --replace to overwrite them)')
    for part in ('entries', 'images', 'diagrams'):
        M.setdefault(part, {}).update(N.get(part, {}))

    done, placed = [], set()
    for p in N.get('place', []):
        if 'into' in p:
            d = D.get(p['into']) or sys.exit(f'no district with key "{p["into"]}"')
            item = {'id': p['id'], 'label': p['label']} if p.get('label') else p['id']
            gs = d.setdefault('groups', [])
            if 'new_group' in p:
                gs.append({'h': p['new_group'], 'items': [item]})
            else:
                g = p.get('group', 0)
                tgt = gs[g] if isinstance(g, int) and g < len(gs) else next((x for x in gs if g in x.get('h', '')), None)
                if tgt is None:
                    sys.exit(f'district "{p["into"]}" has no group "{g}" (use "new_group")')
                tgt['items'].append(item)
            done.append(f'{p["id"]} -> {p["into"]}'); placed.add(p['id'])
        elif 'extra_of' in p:
            d = D.get(p['extra_of']) or sys.exit(f'no district with key "{p["extra_of"]}"')
            d.setdefault('extras', []).append(p['id'])
            done.append(f'{p["id"]} -> chip under {p["extra_of"]}'); placed.add(p['id'])
        elif 'district' in p:
            z = Z.get(p['zone']) or sys.exit(f'no zone with id "{p["zone"]}"')
            kids = z.setdefault('children', [])
            at = len(kids)
            if p.get('after'):
                at = next((k + 1 for k, n in enumerate(kids) if (n.get('key') or n.get('district')) == p['after']), at)
            kids.insert(at, p['district'])
            done.append(f'new district {p["district"]["district"]} in zone {p["zone"]}'); placed.add(p['district']['district'])
            for g in p['district'].get('groups', []):
                placed.update(it if isinstance(it, str) else it['id'] for it in g['items'])
            placed.update(p['district'].get('extras', []))
        elif 'zone_node' in p:
            parent = Z.get(p['zone'])['children'] if p.get('zone') else L['zones']
            parent.append(p['zone_node'])
            done.append(f'new zone {p["zone_node"].get("id", "")}')
    L.setdefault('links', []).extend(N.get('links', []))

    shutil.copy(path, path + '.bak')
    json.dump(M, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f'added {len(N["entries"])} entries' + (f' (replaced: {", ".join(clash)})' if clash else ''))
    for x in done:
        print('  ' + x)
    unplaced = [i for i in N['entries'] if i not in clash and i not in placed]
    if unplaced:
        print('not placed (only reachable from board chips via their parent):', ', '.join(unplaced))


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if a != '--replace']
    if len(args) != 2:
        sys.exit(__doc__)
    main(args[0], args[1], '--replace' in sys.argv)
