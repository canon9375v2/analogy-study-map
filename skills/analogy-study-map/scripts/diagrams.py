"""Compile diagram blocks (as written in map.json) into positioned elements the page renders.

A diagram is a list of blocks, drawn top to bottom at width W (560 = the display board):
  {"title": "text"}                                   bold heading line
  {"text": "text", "color": "terracotta"}             plain paragraph (colors: ink, terracotta, blue, gray)
  {"flow_h": ["step", ...], "colors": [...]}          boxes left -> right with arrows (2-4 steps)
  {"flow_v": ["step", ...], "colors": [...]}          boxes top -> bottom with arrows
  {"bars": [["label", value, "value text"], ...], "hl": 2, "max": 100}   horizontal bars, hl = orange row
  {"table": [["head", ...], [...]], "widths": [..], "hl_rows": [2]}      first row is the header
  {"group": "outer label", "boxes": ["inner", ...], "colors": [...]}     hollow frame holding a row of boxes
  {"racks": [3, 1, 1], "labels": ["rack 1", ...]}     hollow racks holding n small blue squares
  {"raw": [element, ...]}                             elements in the page's own format, offset to here
Box colors: gray = step / fact, orange = the exam answer, blue = an amount.
"""
import math

W_DEFAULT = 560


def tw(s, size=14):
    return sum(size if ord(c) > 0x2e80 else size * 0.6 for c in s.replace('**', ''))


def nlines(s, w, size=14):
    return sum(max(1, math.ceil(tw(l, size) / max(20, w - 24))) for l in s.split('\n'))


class Sink:
    def __init__(self):
        self.n = 0
        self.els = []

    def add(self, d):
        i = f'e{self.n}'
        self.n += 1
        d = {k: (round(v) if isinstance(v, float) else v) for k, v in d.items()}
        d['id'] = i
        self.els.append(d)
        return i


def compile_blocks(blocks, W=W_DEFAULT):
    S = Sink()

    def box(x, y, w, text, color='gray', h=None, kind='rounded'):
        if h is None:
            h = nlines(text, w) * 21 + 20
        return S.add({'type': 'shape', 'kind': kind, 'x': x, 'y': y, 'w': w, 'h': h, 'color': color, 'text': text}), h

    def hollow(x, y, w, h):
        S.add({'type': 'shape', 'kind': 'rect', 'x': x, 'y': y, 'w': w, 'h': h, 'hollow': True, 'text': ''})

    def txt(x, y, wrap, text, color=None, align=None):
        d = {'type': 'text', 'x': x, 'y': y, 'wrap': wrap, 'text': text}
        if color:
            d['color'] = color
        if align:
            d['textAlign'] = align
        S.add(d)
        return nlines(text, wrap) * 20 + 6

    def arrow(a, b, fs, ts):
        S.add({'type': 'arrow', 'from': a, 'to': b, 'fromSide': fs, 'toSide': ts})

    def flow_h(y, steps, colors):
        n = len(steps)
        gap = 56
        bw = (W - gap * (n - 1)) / n
        h = max(nlines(s, bw) for s in steps) * 21 + 20
        ids = [box(k * (bw + gap), y, bw, s, colors[k] if colors else 'gray', h=h)[0] for k, s in enumerate(steps)]
        for a, b in zip(ids, ids[1:]):
            arrow(a, b, 'right', 'left')
        return h

    def flow_v(y, steps, colors, gap=40):
        ids = []
        cy = y
        for k, s in enumerate(steps):
            i, h = box(0, cy, W, s, colors[k] if colors else 'gray')
            ids.append(i)
            cy += h + gap
        for a, b in zip(ids, ids[1:]):
            arrow(a, b, 'bottom', 'top')
        return cy - gap - y

    def bars(y, rows, hl=None, maxv=None):
        maxv = maxv or max(r[1] for r in rows) or 1
        lab_w = min(160, max(60, int(max(tw(r[0]) for r in rows)) + 16))
        val_w = min(140, max(40, int(max(tw(str(r[2])) for r in rows)) + 16))
        pitch = 34
        span = W - lab_w - val_w - 16
        for k, (lab, v, vt) in enumerate(rows):
            ry = y + k * pitch
            txt(0, ry + 3, lab_w, lab, align='right')
            bw = max(6, span * v / maxv)
            S.add({'type': 'shape', 'kind': 'rect', 'x': lab_w + 8, 'y': ry, 'w': bw, 'h': 24,
                   'color': 'orange' if hl == k else 'blue', 'text': ''})
            txt(lab_w + 16 + bw, ry + 3, val_w + 10, str(vt))
        return len(rows) * pitch

    def table(y, rows, widths=None, hl_rows=()):
        ncol = max(len(r) for r in rows)
        if not widths:
            widths = [W // ncol] * ncol
        cols = {f'c{j+1}': {'at': j + 1, 'w': w} for j, w in enumerate(widths)}
        R, fills, h = {}, {}, 0
        for i, row in enumerate(rows):
            r = {'at': i + 1}
            for j, cell in enumerate(row):
                r[f'c{j+1}'] = cell
            R[f'r{i+1}'] = r
            h += max(nlines(c, widths[j] - 4) for j, c in enumerate(row)) * 21 + 15
            if i in hl_rows:
                fills[f'r{i+1}'] = {f'c{len(row)}': 'orange'}
        d = {'type': 'table', 'x': 0, 'y': y, 'cols': cols, 'rows': R}
        if fills:
            d['fills'] = fills
        S.add(d)
        return h + 6

    def group(y, label, boxes, colors):
        th = txt(0, y, W, label)
        n = len(boxes)
        inner = W - 40
        bw = (inner - 20 * (n + 1)) / n
        bh = max(nlines(b, bw) for b in boxes) * 21 + 20
        hollow(0, y + th, inner, bh + 40)
        for k, b in enumerate(boxes):
            box(20 + k * (bw + 20), y + th + 20, bw, b, colors[k] if colors else 'gray', h=bh)
        return th + bh + 40

    def racks(y, counts, labels):
        n = len(counts)
        gap = 24
        rw = (W - gap * (n - 1)) / n
        for k, c in enumerate(counts):
            rx = k * (rw + gap)
            if labels:
                txt(rx, y, rw, labels[k], align='center')
            hollow(rx, y + 24, rw, 76)
            per_row = max(1, int((rw - 8) // 30))
            for m in range(c):
                S.add({'type': 'shape', 'kind': 'rect', 'x': rx + 8 + (m % per_row) * 30, 'y': y + 34 + (m // per_row) * 30,
                       'w': 22, 'h': 22, 'color': 'blue', 'text': ''})
        return 100

    def raw(y, els):
        idmap = {}
        top = min((e.get('y', 0) for e in els if 'y' in e), default=0)
        for e in els:
            d = {k: v for k, v in e.items() if k != 'id'}
            if 'y' in d:
                d['y'] = d['y'] - top + y
            idmap[e.get('id')] = S.add(d)
        for e in S.els[-len(els):]:
            if e['type'] == 'arrow':
                e['from'] = idmap.get(e['from'], e['from'])
                if not isinstance(e['to'], list):
                    e['to'] = idmap.get(e['to'], e['to'])
        bottom = 0
        for e in S.els[-len(els):]:
            if e['type'] == 'shape':
                bottom = max(bottom, e['y'] + e['h'])
            elif e['type'] == 'text':
                bottom = max(bottom, e['y'] + nlines(e['text'], e['wrap']) * 20 + 6)
            elif e['type'] == 'table':
                bottom = max(bottom, e['y'] + sum(21 + 15 for _ in e['rows']))
            elif e['type'] == 'stroke':
                bottom = max(bottom, e['y'] + max(e['points'][1::2] or [0]))
        return bottom - y

    y = 0
    for b in blocks:
        c = b.get('colors')
        if 'title' in b:
            h = txt(0, y, W, f"**{b['title']}**") + 4
        elif 'text' in b:
            h = txt(0, y, W, b['text'], b.get('color'))
        elif 'flow_h' in b:
            h = flow_h(y, b['flow_h'], c)
        elif 'flow_v' in b:
            h = flow_v(y, b['flow_v'], c)
        elif 'bars' in b:
            h = bars(y, b['bars'], b.get('hl'), b.get('max'))
        elif 'table' in b:
            h = table(y, b['table'], b.get('widths'), tuple(b.get('hl_rows', ())))
        elif 'group' in b:
            h = group(y, b['group'], b['boxes'], c)
        elif 'racks' in b:
            h = racks(y, b['racks'], b.get('labels'))
        elif 'raw' in b:
            h = raw(y, b['raw'])
        else:
            raise ValueError(f'unknown diagram block: {list(b)}')
        y += h + 28
    return S.els
