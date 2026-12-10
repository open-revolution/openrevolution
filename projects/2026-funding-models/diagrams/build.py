#!/usr/bin/env python3
"""Build the funding-model diagrams.

Each diagram is a JSON file in assets/funding/models/ (the source); this script
writes the SVG beside it. Run from the repository root:

    python3 projects/2026-funding-models/diagrams/build.py

One style for every diagram: each box carries its role (who pays, who makes
it, who uses it). Solid arrow = money, dashed = the good, dotted = a rule or information.
Colours live in PALETTE only; change them here and rebuild.
"""
import glob, json, os, sys
from xml.sax.saxutils import escape

PALETTE = {
    # The site's palette (custom.css --or-*): ink on paper, the cover yellow for the open good, red for money.
    "ink": "#1a1814",      # outlines and text
    "muted": "#6d675a",    # secondary text, rules
    "paper": "#fffdf7",    # box fill
    "money": "#b3311f",    # money arrows
    "good": "#1a1814",     # the good and its arrows (dashed)
    "open": "#f8d858",     # fill of an open good
    "openline": "#1a1814",
    "closed": "#e9e4d4",   # fill of a closed good
    "fund": "#fffdf7",     # fill of a fund / pot of money
}
FONT = "Jost, -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
W = 480
LH = 20  # line height


def text_block(x, y, lines, cls, anchor="middle"):
    """Lines centred vertically on y."""
    out = []
    y0 = y - (len(lines) - 1) * LH / 2
    for i, ln in enumerate(lines):
        out.append(f'<text x="{x:.0f}" y="{y0 + i * LH:.0f}" class="{cls}" text-anchor="{anchor}" dominant-baseline="central">{escape(ln)}</text>')
    return "\n".join(out)


def node_svg(n):
    x, y, w, h = n["x"], n["y"], n["w"], n["h"]
    kind = n.get("kind", "actor")
    out = []
    if kind == "actor":
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" class="actor"/>')
    elif kind == "faint":
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" class="actor faint"/>')
    elif kind == "fund":
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2:.0f}" class="fund"/>')
    elif kind in ("open", "closed"):
        c = 14  # folded corner
        out.append(f'<path d="M{x},{y} h{w-c} l{c},{c} v{h-c} h{-w} z" class="good {kind}"/>')
        out.append(f'<path d="M{x+w-c},{y} v{c} h{c}" class="fold {kind}"/>')
    if n.get("role"):
        rw = len(n["role"]) * 8.6 + 8
        out.append(f'<rect x="{x-2}" y="{y-20}" width="{rw:.0f}" height="15" class="labelbg"/>')
        out.append(f'<text x="{x+2}" y="{y-8}" class="band">{escape(n["role"].upper())}</text>')
    label = n["label"].split("\n")
    sub = n.get("sub", "").split("\n") if n.get("sub") else []
    cx, cy = x + w / 2, y + h / 2
    total = len(label) + len(sub)
    top = cy - (total - 1) * LH / 2
    for i, ln in enumerate(label):
        out.append(f'<text x="{cx:.0f}" y="{top + i*LH:.0f}" class="label" text-anchor="middle" dominant-baseline="central">{escape(ln)}</text>')
    for j, ln in enumerate(sub):
        out.append(f'<text x="{cx:.0f}" y="{top + (len(label)+j)*LH:.0f}" class="sub" text-anchor="middle" dominant-baseline="central">{escape(ln)}</text>')
    return "\n".join(out)


def anchor(n, side, shift=0):
    x, y, w, h = n["x"], n["y"], n["w"], n["h"]
    if side == "top":
        return (x + w / 2 + shift, y)
    if side == "bottom":
        return (x + w / 2 + shift, y + h)
    if side == "left":
        return (x, y + h / 2 + shift)
    return (x + w, y + h / 2 + shift)


def edge_svg(e, nodes):
    a, b = nodes[e["from"]], nodes[e["to"]]
    kind = e.get("kind", "money")
    p0 = anchor(a, e.get("fromSide", "bottom"), e.get("fromShift", 0))
    p1 = anchor(b, e.get("toSide", "top"), e.get("toShift", 0))
    pts = [p0] + [tuple(p) for p in e.get("via", [])] + [p1]
    d = "M" + " L".join(f"{px:.0f},{py:.0f}" for px, py in pts)
    if kind == "blocked":
        (ax, ay), (bx, by) = pts[-2], pts[-1]
        import math
        L = math.hypot(bx - ax, by - ay) or 1
        ux, uy = (bx - ax) / L, (by - ay) / L
        ex, ey = bx - ux * 10, by - uy * 10
        d = "M" + " L".join(f"{px:.0f},{py:.0f}" for px, py in pts[:-1]) + f" L{ex:.0f},{ey:.0f}"
        out = [f'<path d="{d}" class="edge rule"/>',
               f'<path d="M{ex - uy*9:.0f},{ey + ux*9:.0f} L{ex + uy*9:.0f},{ey - ux*9:.0f}" class="edge bar"/>']
        kind = "rule"
    else:
        out = [f'<path d="{d}" class="edge {kind}" marker-end="url(#arrow-{kind})"/>']
    if e.get("label"):
        lines = e["label"].split("\n")
        if "labelAt" in e:
            lx, ly = e["labelAt"]
        else:
            i = len(pts) // 2
            (ax, ay), (bx, by) = pts[i - 1], pts[i]
            lx, ly = (ax + bx) / 2, (ay + by) / 2
        anchor_ = e.get("labelAnchor", "start")
        dx = e.get("labelDx", 8 if anchor_ == "start" else (-8 if anchor_ == "end" else 0))
        wmax = max(len(l) for l in lines) * 7.7 + 8
        hh = len(lines) * LH
        bx0 = lx + dx - (0 if anchor_ == "start" else (wmax if anchor_ == "end" else wmax / 2)) - (4 if anchor_ == "start" else -4 if anchor_ == "end" else 0)
        if e.get("labelBg"):
            out.append(f'<rect x="{bx0:.0f}" y="{ly - hh/2:.0f}" width="{wmax:.0f}" height="{hh:.0f}" class="labelbg"/>')
        out.append(text_block(lx + dx, ly, lines, f"elabel {kind}", anchor_))
    return "\n".join(out)


def legend(y, kinds):
    items = {"money": "money", "good": "the good", "rule": "a rule or information"}
    out = [f'<line x1="16" y1="{y-18}" x2="{W-16}" y2="{y-18}" class="rulerline"/>']
    x = 16
    for k in ("money", "good", "rule"):
        if k not in kinds:
            continue
        out.append(f'<path d="M{x},{y} L{x+34},{y}" class="edge {k}" marker-end="url(#arrow-{k})"/>')
        out.append(f'<text x="{x+44}" y="{y}" class="legend" dominant-baseline="central">{items[k]}</text>')
        x += 44 + len(items[k]) * 7.8 + 20
    return "\n".join(out)


def build(spec):
    P = PALETTE
    H = spec["height"]
    nodes = {n["id"]: n for n in spec["nodes"]}
    kinds = {"rule" if e.get("kind") == "blocked" else e.get("kind", "money") for e in spec["edges"]}
    style = f"""
  :root {{ --ink:{P['ink']}; --muted:{P['muted']}; --paper:{P['paper']}; --money:{P['money']}; --good:{P['good']}; --open:{P['open']}; --openline:{P['openline']}; --closed:{P['closed']}; --fund:{P['fund']}; }}
  text {{ font-family:{FONT}; fill:var(--ink); }}
  .bg {{ fill:var(--paper); }}
  .actor {{ fill:var(--paper); stroke:var(--ink); stroke-width:1.5; }}
  .faint {{ stroke-dasharray:4 4; stroke:var(--muted); }}
  .fund {{ fill:var(--fund); stroke:var(--money); stroke-width:1.5; }}
  .good {{ stroke-width:1.5; }}
  .good.open {{ fill:var(--open); stroke:var(--openline); }}
  .good.closed {{ fill:var(--closed); stroke:var(--ink); }}
  .fold {{ fill:none; stroke-width:1.5; }}
  .fold.open {{ stroke:var(--openline); }}
  .fold.closed {{ stroke:var(--ink); }}
  .label {{ font-size:17px; font-weight:600; }}
  .sub {{ font-size:14.5px; fill:var(--muted); }}
  .band {{ font-size:12.5px; font-weight:600; letter-spacing:.03em; fill:var(--muted); }}
  .edge {{ fill:none; stroke-width:2.25; }}
  .edge.money {{ stroke:var(--money); }}
  .edge.good {{ stroke:var(--good); stroke-dasharray:7 5; }}
  .edge.rule {{ stroke:var(--muted); stroke-dasharray:2 5; stroke-linecap:round; }}
  .edge.bar {{ stroke:var(--ink); stroke-width:3; stroke-linecap:round; }}
  .elabel {{ font-size:14.5px; }}
  .elabel.money {{ fill:var(--money); }}
  .elabel.good {{ fill:var(--good); }}
  .elabel.rule {{ fill:var(--muted); }}
  .labelbg {{ fill:var(--paper); }}
  .legend {{ font-size:14px; fill:var(--muted); }}
  .rulerline {{ stroke:var(--closed); stroke-width:1; }}
"""
    markers = "".join(
        f'<marker id="arrow-{k}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="var(--{c})"/></marker>'
        for k, c in (("money", "money"), ("good", "good"), ("rule", "muted")))
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t d">',
        f'<title id="t">{escape(spec["title"])}</title>',
        f'<desc id="d">{escape(spec["desc"])}</desc>',
        f"<style>{style}</style>",
        f"<defs>{markers}</defs>",
        f'<rect class="bg" width="{W}" height="{H}"/>',
    ]
    for b in spec.get("bands", []):
        parts.append(f'<text x="16" y="{b["y"]}" class="band">{escape(b["label"].upper())}</text>')
    for e in spec["edges"]:
        parts.append(edge_svg(e, nodes))
    for n in spec["nodes"]:
        parts.append(node_svg(n))
    parts.append(legend(H - 20, kinds))
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    root = os.path.abspath(os.path.join(here, "..", "..", ".."))
    files = sorted(glob.glob(os.path.join(root, "assets", "funding", "models", "*.json")))
    only = sys.argv[1:]
    for f in files:
        if only and not any(o in f for o in only):
            continue
        spec = json.load(open(f))
        open(f[:-5] + ".svg", "w").write(build(spec))
        print("built", os.path.relpath(f[:-5] + ".svg", root))


if __name__ == "__main__":
    main()
