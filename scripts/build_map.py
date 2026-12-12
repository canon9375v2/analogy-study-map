#!/usr/bin/env python3
"""Build the study-map page from map.json.

usage: build_map.py <map.json> <out_dir>
Writes <out_dir>/index.html (page with the data inside) and <out_dir>/map.json (a copy, so the
artifact keeps its own source for adding features later). Prints a check report; exit code 1 on errors.
"""
import json, os, sys, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from diagrams import compile_blocks

HERE = os.path.dirname(os.path.abspath(__file__))
TPL = os.path.join(HERE, '..', 'assets', 'page.tpl.html')
KEEP = ('n', 'p', 'c', 'a', 'o', 'e', 'pts', 'num', 'kw', 'trap', 'q', 'gap')


def svg_uri(s):
    s = s.strip()
    if s.startswith('data:'):
        return s
    if not s.startswith('<svg'):
        raise ValueError('image is neither a data: URI nor <svg>')
    if 'xmlns=' not in s[:200]:
        s = s.replace('<svg', '<svg xmlns="http://www.w3.org/2000/svg"', 1)
    return 'data:image/svg+xml,' + urllib.parse.quote(s, safe=" =:/;,'()-.")


def walk(node, out):
    if 'district' in node:
        out.append(node)
    for k in node.get('children', []):
        walk(k, out)


def main(src, out_dir):
    M = json.load(open(src, encoding='utf-8'))
    E, errs, warns, gaps = M['entries'], [], [], {}

    for i, e in E.items():
        for f in ('n', 'a', 'o'):
            if not e.get(f):
                errs.append(f'{i}: missing "{f}"')
        if e.get('p') and e['p'] not in E:
            errs.append(f'{i}: parent "{e["p"]}" is not an entry')
        for f, what in (('kw', 'no exam keywords (kw)'), ('q', 'no self-test question (q)'), ('trap', 'no traps (trap)')):
            if not e.get(f):
                gaps.setdefault(what, []).append(i)

    dists, placed = [], set()
    for z in M['layout']['zones']:
        walk(z, dists)
    keys = set()
    for d in dists:
        key = d.get('key') or d['district']
        if key in keys:
            errs.append(f'layout: district key "{key}" used twice (give one a "key")')
        keys.add(key)
        if not d.get('static') and d['district'] not in E:
            errs.append(f'layout: district "{d["district"]}" is not an entry')
        placed.add(d['district'])
        for g in d.get('groups', []):
            for it in g['items']:
                iid = it if isinstance(it, str) else it['id']
                if iid not in E:
                    errs.append(f'layout: item "{iid}" is not an entry')
                placed.add(iid)
        for x in d.get('extras', []):
            if x not in E:
                errs.append(f'layout: extra "{x}" is not an entry')
            placed.add(x)
    zone_entries = set()

    def zwalk(n):
        if n.get('entry'):
            zone_entries.add(n['entry'])
        for k in n.get('children', []):
            zwalk(k)
    for z in M['layout']['zones']:
        zwalk(z)
    for i in E:
        if i not in placed and i not in zone_entries:
            warns.append(f'{i}: not placed on the map (only reachable from the board chips)')
    anchors = keys | {z for z in _zone_ids(M['layout']['zones'])}
    for a, b, *_ in M['layout'].get('links', []):
        for x in (a, b):
            if x not in anchors:
                errs.append(f'links: "{x}" is neither a district key nor a zone id')

    IMG = {}
    for k, v in M.get('images', {}).items():
        try:
            IMG[k] = svg_uri(v)
        except ValueError as ex:
            errs.append(f'image {k}: {ex}')
    nopic = [i for i in E if i not in IMG]

    DG = {}
    for k, blocks in M.get('diagrams', {}).items():
        if k not in E:
            warns.append(f'diagram "{k}" has no entry')
        try:
            DG[k] = compile_blocks(blocks)
        except Exception as ex:
            errs.append(f'diagram {k}: {ex}')

    data = {
        'T': {'title': M['title'], 'subtitle': M.get('subtitle', ''), 'start': M.get('start', ''), 'labels': M.get('labels', {})},
        'D': {i: {f: e[f] for f in KEEP if f in e} | {'i': i} for i, e in E.items()},
        'IMG': IMG, 'L': M['layout'], 'DG': DG,
    }
    blob = json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    tpl = open(TPL, encoding='utf-8').read()
    html = (tpl.replace('/*DATA*/', blob)
               .replace('{{TITLE}}', _esc(M['title']))
               .replace('{{LANG}}', _esc(M.get('lang', 'en')))
               .replace('{{SUBTITLE}}', _esc(M.get('subtitle', '')))
               .replace('{{SEARCH}}', _esc(M.get('search', M.get('subtitle', '')))))
    os.makedirs(out_dir, exist_ok=True)
    open(os.path.join(out_dir, 'index.html'), 'w', encoding='utf-8').write(html)
    json.dump(M, open(os.path.join(out_dir, 'map.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

    print(f'entries {len(E)} | on map {len(placed & set(E))} | pictures {len(IMG)} | diagrams {len(DG)} | page {len(html)//1024} KB')
    if nopic:
        print('no own picture (uses parent\'s or a plain tile):', ', '.join(nopic))
    for what, ids in gaps.items():
        print(f'gap: {what}: {len(ids)} entries: ' + ', '.join(ids))
    for w in warns:
        print('warn:', w)
    for e in errs:
        print('ERROR:', e)
    return 1 if errs else 0


def _zone_ids(zs):
    for z in zs:
        if z.get('id'):
            yield z['id']
        yield from _zone_ids([k for k in z.get('children', []) if 'district' not in k])


def _esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('"', '&quot;')


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1], sys.argv[2]))
