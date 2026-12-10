#!/usr/bin/env python3
"""Source for the classification diagrams. Run `python3 build.py` in this folder.

It rewrites the SVG files here, and the copy of each diagram that sits inline in the pages
(`funding/choosing.md`, `funding/terminology.md`) inside `<figure class="or-diagram" id="diagram-NAME">`.
Inline copies are what readers see: they take the page font, the site palette and working links.

Style follows the site's diagram style: line work in `--or-ink`, grey in `--or-muted`, no fill unless
`--or-diagram-fill` is set, dashed for rare or indirect, no label under 14. Diagrams are 480 units wide,
not 720, so that the text stays readable on a phone. The trees are data (TREES); the two schematics
(ecosystem, framework) are drawn by hand further down.
"""
import re
from html import escape
from pathlib import Path

HERE = Path(__file__).parent
ROOT = HERE.parents[2]
PAGES = [ROOT / "funding" / "choosing.md", ROOT / "funding" / "terminology.md", ROOT / "handbook" / "index.md", ROOT / "funding" / "index.md", ROOT / "handbook" / "how-to-choose.md"]
W = 480
FS = 15
SMALL = 14
MODELS = "/funding/models/"

INK = "var(--or-ink, #1c1b19)"
MUTED = "var(--or-muted, #77736a)"
FILL = "var(--or-diagram-fill, none)"
FONT = 'ui-sans-serif, system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif'

CLS = {
    "": f'fill="{INK}"',
    "q": f'fill="{INK}" font-weight="700"',
    "a": f'fill="{MUTED}" font-size="{SMALL}" font-style="italic"',
    "sub": f'fill="{MUTED}" font-size="{SMALL}"',
    "qrare": f'fill="{MUTED}" font-weight="700"',
}
LINE = f'fill="none" stroke="{INK}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"'
LINE_RARE = f'fill="none" stroke="{MUTED}" stroke-width="1.5" stroke-linecap="round" stroke-dasharray="4 4"'
LINE_INDIRECT = f'fill="none" stroke="{INK}" stroke-width="1.5" stroke-linecap="round" stroke-dasharray="4 4"'
BOX = f'fill="{FILL}" stroke="{INK}" stroke-width="1.5"'
BOX_RARE = f'fill="none" stroke="{MUTED}" stroke-width="1.5" stroke-dasharray="4 4"'


def svg(name, height, body, title, inline, W=W):
    """Standalone file (inline=False) or the copy that goes in a page (inline=True)."""
    font = "inherit" if inline else FONT
    marker = (f'<defs><marker id="arrow-{name}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">'
              f'<path d="M1,1 L9,5 L1,9" {LINE}/></marker></defs>')
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {height}" width="100%" role="img" aria-label="{escape(title)}" '
        f'font-size="{FS}" style="font-family: {escape(font)}; max-width: {W}px; min-width: 0; height: auto">\n'
        f'{marker}\n{body}\n</svg>'
    )


def text(x, y, s, cls="", anchor=None, underline=False):
    extra = (f' text-anchor="{anchor}"' if anchor else "") + (' text-decoration="underline"' if underline else "")
    return f'<text x="{x}" y="{y}" {CLS[cls]}{extra}>{escape(s)}</text>'


def wrap(text, width_px, size, bold=False):
    per = size * (0.61 if bold else 0.57)
    limit = max(8, int(width_px / per))
    lines, cur = [], ""
    for word in text.split():
        if cur and len(cur) + 1 + len(word) > limit:
            lines.append(cur)
            cur = word
        else:
            cur = (cur + " " + word).strip()
    if cur:
        lines.append(cur)
    return lines


# --- Trees -----------------------------------------------------------------
# Node keys: a = the answer that leads here; q = a question or heading; model = (name, slug);
# sub = small grey note; rare = drawn dashed and grey; kids = children.

def M(name, slug, sub=None, rare=False, a=None):
    return {"model": (name, slug), "sub": sub, "rare": rare, "a": a}


MODEL = {
    "monopoly": ("Monopoly rights", "monopoly-rights"),
    "remuneration": ("Remuneration rights", "remuneration-rights"),
    "grants": ("Grants", "grants"),
    "prizes": ("Prizes", "prizes"),
    "complementary": ("Complementary goods and services", "complementary-goods"),
    "mandating": ("Mandating and regulation", "mandating"),
    "commons": ("Commons-based peer production", "commons-based-peer-production"),
}

# A model box links to its page only when its slug is here. Take a slug out to draw its box without a link.
LIVE = {slug for _, slug in MODEL.values()}

TREES = {
    "tree-of-models": {
        "title": "The tree of funding models",
        "root": {"q": "Paid or free provision: are suppliers paid money?", "kids": [
            {"a": "Paid", "q": "Who decides who gets how much?", "kids": [
                {"a": "Market allocation: use decides", "kids": [
                    M(*MODEL["monopoly"], sub="Users pay. Access is closed."),
                    M(*MODEL["remuneration"], sub="A fund pays in proportion to use or impact. Access is open."),
                ]},
                {"a": "Non-market: a funder decides", "kids": [
                    M(*MODEL["grants"], sub="Unconditional, upfront: pays for output."),
                    M(*MODEL["prizes"], sub="Conditional, afterwards: pays for outcome."),
                ]},
            ]},
            {"a": "Free", "q": "Why do suppliers supply?", "kids": [
                M(*MODEL["complementary"], sub="To sell something else alongside."),
                M(*MODEL["mandating"], sub="Because they have to.", rare=True),
                M(*MODEL["commons"], sub="Ethics, reputation, the “warm fuzzies”.", rare=True),
            ]},
        ]},
    },
    "choose-start": {
        "title": "Decision tree 1: start here",
        "root": {"q": "What are you trying to do?", "kids": [
            {"a": "Maximize access: the good open to everyone", "q": "Where can the money for the first copy come from?", "kids": [
                M(*MODEL["mandating"], a="None is needed: the good already exists in others’ hands and an authority can require that it is shared", rare=True),
                {"a": "A funder: government, philanthropy or a club of users", "note": "Grants, prizes or remuneration rights. Go to tree 2."},
                {"a": "No funder", "note": "Complementary goods and services, or commons-based peer production. Go to tree 3."},
            ]},
            {"a": "Cover your costs, with the good open to most", "note": "A mix: monopoly rights for those who pay, plus one of the open models."},
            M(*MODEL["monopoly"], a="Make as much money as possible", sub="Fees pay for the first copy. Access is closed."),
        ]},
    },
    "choose-funder": {
        "title": "Decision tree 2: a funder pays. Grants, prizes or remuneration rights?",
        "root": {"q": "Are you funding one defined result, or a continuing stream of many works by many makers?", "kids": [
            {"a": "One defined result", "q": "Do you know who is best placed to deliver it?", "kids": [
                M(*MODEL["grants"], a="Yes", sub="Commission it: a fixed fee for the output."),
                M(*MODEL["prizes"], a="No", sub="An end prize if makers can fund the work themselves; milestone prizes, or grants to several teams, if not."),
            ]},
            {"a": "A stream of works", "q": "Is there a measure of use or impact that people accept as fair?", "kids": [
                M(*MODEL["remuneration"], a="Yes", sub="Fix the fund and let use or impact divide it. Needs a funder committed to a standing fund: rare today."),
                M(*MODEL["grants"], a="No", sub="Unconditional funding, as for basic research."),
            ]},
        ]},
    },
    "choose-free": {
        "title": "Decision tree 3: no funder. Can the good be supplied free?",
        "root": {"q": "Do suppliers have something to sell that sells better when the good is free?", "kids": [
            M(*MODEL["complementary"], a="Yes", sub="Direct: services, hosting. Indirect: advertising. Check it earns enough to pay for the good itself."),
            {"a": "No", "q": "Will enough people do the work unpaid, and keep doing it?", "kids": [
                M(*MODEL["commons"], a="Yes", rare=True, sub="Works for small goods; hard to keep up at quality."),
                {"a": "No", "note": "Free provision will not work. Go back to tree 1 and find a funder, or charge."},
            ]},
        ]},
    },
}

PAD, INDENT, LH = 14, 24, 20


def render_tree(name, spec, inline):
    out, y = [], [PAD + 6]

    def node(n, depth):
        """Draw n at depth; return the y its branch line meets it at."""
        x = PAD + depth * INDENT
        avail = W - x - PAD
        anchor = y[0] + 10
        rare = n.get("rare")
        if n.get("a"):
            for line in wrap(n["a"], avail, SMALL):
                out.append(text(x, y[0] + 14, line, "a"))
                y[0] += 18
        if n.get("q"):
            for line in wrap(n["q"], avail, FS, bold=True):
                out.append(text(x, y[0] + 15, line, "q"))
                y[0] += LH
        if n.get("note"):
            for line in wrap(n["note"], avail, FS):
                out.append(text(x, y[0] + 15, line))
                y[0] += LH
        if n.get("model"):
            label, slug = n["model"]
            lines = wrap(label, avail - 20, FS, bold=True)
            bw = min(avail, max(len(l) for l in lines) * FS * 0.6 + 22)
            bh = 12 + LH * len(lines)
            y[0] += 3
            g = [f'<rect x="{x}" y="{y[0]}" width="{bw:.0f}" height="{bh}" rx="3" {BOX_RARE if rare else BOX}/>']
            for i, line in enumerate(lines):
                g.append(text(x + 11, y[0] + 21 + i * LH, line, "qrare" if rare else "q", underline=slug in LIVE))
            g = "".join(g)
            if slug in LIVE:
                g = f'<a href="{MODELS}{slug}" target="_top">{g}</a>'
            out.append(g)
            y[0] += bh + 4
        if n.get("sub"):
            for line in wrap(n["sub"], avail, SMALL):
                out.append(text(x, y[0] + 14, line, "sub"))
                y[0] += 18
        y[0] += 8
        kids = n.get("kids") or []
        if kids:
            trunk_x = x + 6
            start = y[0] - 4
            last = start
            for k in kids:
                ky = node(k, depth + 1)
                out.append(f'<path d="M{trunk_x},{ky} H{x + INDENT - 5}" {LINE_RARE if k.get("rare") else LINE}/>')
                last = ky
            out.append(f'<path d="M{trunk_x},{start} V{last}" {LINE}/>')
        return anchor

    node(spec["root"], 0)
    return svg(name, y[0] + PAD - 6, "\n".join(out), spec["title"], inline)


# --- Schematics --------------------------------------------------------------

def ecosystem(name, inline):
    cx, cy, r = 240, 215, 62
    arrow = lambda d, style=LINE: f'<path d="{d}" {style} marker-end="url(#arrow-{name})"/>'
    t = lambda x, y, s, cls="", anchor="middle": text(x, y, s, cls, anchor)
    b = [
        f'<circle cx="{cx}" cy="{cy}" r="{r}" {BOX}/>',
        t(cx, cy + 5, "Digital good", "q"),
        # users, top
        t(cx, 30, "Users", "q"), t(cx, 49, "free or charged", "sub"),
        arrow(f"M{cx},{cy - r - 4} V62"),
        t(cx + 10, 112, "the good", "a", "start"),
        # suppliers, left
        t(62, cy - 2, "Suppliers", "q"), t(62, cy + 17, "paid or not?", "sub"), t(62, cy + 34, "how paid?", "sub"),
        arrow(f"M110,{cy + 6} H{cx - r - 5}"),
        t(143, cy + 25, "work", "a"),
        # entrepreneur, right
        t(412, cy - 2, "Entrepreneur", "q"), t(412, cy + 17, "/ owners", "q"),
        arrow(f"M356,{cy + 6} H{cx + r + 5}"),
        # funders, bottom
        t(cx, 392, "Funders", "q"), t(cx, 411, "government and philanthropists,", "sub"), t(cx, 428, "users, clubs", "sub"),
        arrow(f"M{cx},374 V{cy + r + 5}"),
        t(cx + 10, 334, "money", "a", "start"),
        # the money that reaches suppliers
        arrow(f"M{cx - 22},64 C{cx - 22},150 {cx - 40},{cy - 28} 116,{cy - 26}", LINE_INDIRECT),
        t(150, 150, "$$", "q"),
    ]
    return svg(name, 446, "\n".join(b), "The digital good ecosystem", inline)


def framework(name, inline):
    b = []
    arrow = lambda d: b.append(f'<path d="{d}" {LINE} marker-end="url(#arrow-{name})"/>')
    note = lambda x, y, s: b.append(text(x, y, s, "a"))

    def box(x, y, w, h, label, cls="q", dashed=False):
        b.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" {BOX}{" stroke-dasharray=\'4 4\'" if dashed else ""}/>')
        b.append(text(x + w / 2, y + h / 2 + 5, label, cls, "middle"))

    box(150, 14, 180, 44, "Business model")
    arrow("M240,58 V100"); note(250, 84, "decompose into")
    box(150, 102, 180, 44, "Building blocks")
    for i, lab in enumerate(["Revenue model", "Legal structure", "Supplier remuneration"]):
        box(8 + i * 156, 156, 152, 34, lab, "sub")
    arrow("M240,190 V250"); note(250, 216, "assemble according to"); note(250, 234, "constraints")
    box(150, 252, 180, 44, "Types")
    arrow("M240,296 V338"); note(250, 322, "fill in the details")
    box(150, 340, 180, 44, "Detailed model", dashed=True)
    arrow("M330,274 H372 V426 H332"); note(382, 352, "evaluate"); note(382, 370, "against")
    box(150, 404, 180, 44, "Features")
    for i, lab in enumerate(["Access", "Profitability", "Quality"]):
        box(8 + i * 156, 458, 152, 34, lab, "sub")
    arrow("M240,492 V536"); note(250, 520, "sum up to")
    box(110, 538, 260, 44, "Outcomes: social welfare, profit")
    return svg(name, 596, "\n".join(b), "How the pieces fit together", inline)


# --- The one-page flowchart (handbook landing) ---------------------------------
# A ladder: questions down the left, each "yes" leaves to the right for a model. Each leaf: (caption, model key, lines, rare).

FLOW = [
    ("What are you trying to do?", "Maximize access: open to everyone",
     [("Make as much money as possible", "monopoly", ["Monopoly rights"], False),
      ("Cover your costs, open to most", "mix", ["A mix: fees for some,", "open for the rest"], False)]),
    ("Does it already exist in others’ hands, and can an authority require that it is shared?", "No",
     [(None, "mandating", ["Mandating and", "regulation"], True)]),
    ("Is there a funder? Government, philanthropy or a club of users.", "No",
     [("One result, and you know who can deliver it", "grants", ["Grants"], False),
      ("One result, and you don’t know who", "prizes", ["Prizes"], False),
      ("A stream of works, with use you can measure", "remuneration", ["Remuneration rights"], False)]),
    ("Do you have something to sell that sells better when the good is free?", "No",
     [(None, "complementary", ["Complementary goods", "and services"], False)]),
    ("Will enough people do the work unpaid, and keep doing it?", "No",
     [(None, "commons", ["Commons-based", "peer production"], True)]),
]
ACCENT = "var(--or-accent, #f8d858)"


def flowchart(name, inline):
    QX, QW, TRUNK, LX, LW = 12, 222, 258, 276, 192
    b, y = [], 14
    arrow = lambda d, style=LINE: b.append(f'<path d="{d}" {style} marker-end="url(#arrow-{name})"/>')
    b.append(text(QX, y + 14, "Start: one digital good to pay for", "sub"))
    b.append(text(LX, y + 14, "Yellow: the good is open", "sub")); y += 30
    for i, (question, no_label, leaves) in enumerate(FLOW):
        qlines = wrap(question, QW - 22, FS, bold=True)
        qh = 18 + LH * len(qlines)
        # lay out the leaves first to know the row height
        placed, ly = [], y
        for caption, key, lines, rare in leaves:
            clines = wrap(caption, LW, SMALL) if caption else []
            bh = 14 + LH * len(lines)
            placed.append((clines, key, lines, rare, ly, ly + 18 * len(clines) + (4 if clines else 0), bh))
            ly += 18 * len(clines) + (4 if clines else 0) + bh + 12
        row_h = max(qh, ly - 12 - y)
        if len(leaves) == 1:  # centre a single leaf on its question
            clines, key, lines, rare, top, box_y, bh = placed[0]
            placed[0] = (clines, key, lines, rare, top, y + (row_h - bh) / 2, bh)
        qy = y + (row_h - qh) / 2 if len(leaves) == 1 else y
        qc = qy + qh / 2
        b.append(f'<rect x="{QX}" y="{qy:.0f}" width="{QW}" height="{qh}" rx="3" {BOX}/>')
        for j, line in enumerate(qlines):
            b.append(text(QX + 11, qy + 24 + j * LH, line, "q"))
        centres = []
        for clines, key, lines, rare, top, box_y, bh in placed:
            for j, line in enumerate(clines):
                b.append(text(LX, top + 14 + j * 18, line, "sub"))
            label, slug = MODEL.get(key, (None, None))
            closed = key in ("monopoly", "mix")
            style = BOX_RARE if rare else BOX if closed else f'fill="{ACCENT}" stroke="{INK}" stroke-width="1.5"'
            g = f'<rect x="{LX}" y="{box_y:.0f}" width="{LW}" height="{bh}" rx="3" {style}/>'
            for j, line in enumerate(lines):
                g += text(LX + 11, box_y + 23 + j * LH, line, "qrare" if rare else "q", underline=slug in LIVE or key == "mix")
            href = "/funding/choosing#mixing-models" if key == "mix" else f"{MODELS}{slug}"
            b.append(f'<a href="{href}" target="_top">{g}</a>' if slug in LIVE or key == "mix" else g)
            centres.append((box_y + bh / 2, rare))
        if i:
            b.append(text(QX + QW + 5, qc - 7, "Yes", "a"))
        if len(centres) == 1:
            arrow(f"M{QX + QW},{qc:.0f} H{LX - 3}", LINE_RARE if centres[0][1] else LINE)
        else:
            b.append(f'<path d="M{QX + QW},{qc:.0f} H{TRUNK} M{TRUNK},{min(qc, centres[0][0]):.0f} V{centres[-1][0]:.0f}" {LINE}/>')
            for c, rare in centres:
                arrow(f"M{TRUNK},{c:.0f} H{LX - 3}")
        y += row_h
        arrow(f"M{QX + 40},{(qy + qh):.0f} V{y + 33}")
        b.append(text(QX + 50, y + 22, no_label, "a"))
        y += 36
    b.append(text(QX, y + 16, "No model fits yet.", "q"))
    b.append(text(QX, y + 36, "Go back: find a funder, or charge some users."))
    return svg(name, y + 50, "\n".join(b), "Which funding model? One flowchart", inline)


def flowchart_wide(name, inline):
    """The same ladder laid across the page: questions left to right, models below each. For wide screens."""
    WW, CW, GAPS, Y0, PAD = 1200, 204, [81, 33, 33, 33], 30, 9
    xs = [0]
    for g in GAPS:
        xs.append(xs[-1] + CW + g)
    b = []
    arrow = lambda d, style=LINE: b.append(f'<path d="{d}" {style} marker-end="url(#arrow-{name})"/>')
    b.append(text(0, 15, "Start: one digital good to pay for", "sub"))
    b.append(text(WW, 15, "Yellow: the good is open", "sub", anchor="end"))
    wrapped = [wrap(q, CW - 22, FS, bold=True) for q, _, _ in FLOW]
    QH = 18 + LH * max(len(w) for w in wrapped)
    qc, bottom = Y0 + QH / 2, 0
    for i, (question, no_label, leaves) in enumerate(FLOW):
        x = xs[i]
        b.append(f'<rect x="{x + 1}" y="{Y0}" width="{CW - 2}" height="{QH}" rx="3" {BOX}/>')
        for j, line in enumerate(wrapped[i]):
            b.append(text(x + 12, Y0 + 24 + j * LH, line, "q"))
        if i + 1 < len(FLOW):
            arrow(f"M{x + CW},{qc:.0f} H{xs[i + 1] - 2}")
            mid = x + CW + GAPS[i] / 2
            if i == 0:
                b.append(text(mid, qc - 26, "Maximize", "a", anchor="middle"))
                b.append(text(mid, qc - 9, "access", "a", anchor="middle"))
            else:
                b.append(text(mid, qc - 8, "No", "a", anchor="middle"))
        TX, LX, LW = x + 9, x + 22, CW - 23
        y = Y0 + QH + 30
        if i:
            b.append(text(TX + 8, Y0 + QH + 19, "Yes", "a"))
        centres = []
        for caption, key, _, rare in leaves:
            for line in (wrap(caption, LW, SMALL) if caption else []):
                b.append(text(LX, y + 12, line, "sub")); y += 18
            y += 5 if caption else 0
            label, slug = MODEL.get(key, ("A mix: fees for some, open for the rest", None))
            lines = wrap(label, LW - 2 * PAD, FS, bold=True)
            bh = 14 + LH * len(lines)
            closed = key in ("monopoly", "mix")
            style = BOX_RARE if rare else BOX if closed else f'fill="{ACCENT}" stroke="{INK}" stroke-width="1.5"'
            g = f'<rect x="{LX}" y="{y:.0f}" width="{LW}" height="{bh}" rx="3" {style}/>'
            for j, line in enumerate(lines):
                g += text(LX + PAD + 2, y + 23 + j * LH, line, "qrare" if rare else "q", underline=True)
            href = "/funding/choosing#mixing-models" if key == "mix" else f"{MODELS}{slug}"
            b.append(f'<a href="{href}" target="_top">{g}</a>')
            centres.append((y + bh / 2, rare))
            y += bh + 14
        style = LINE_RARE if all(r for _, r in centres) else LINE
        b.append(f'<path d="M{TX},{Y0 + QH} V{centres[-1][0]:.0f}" {style}/>')
        for c, rare in centres:
            arrow(f"M{TX},{c:.0f} H{LX - 3}", style)
        bottom = max(bottom, y)
        if i + 1 == len(FLOW):
            b.append(text(LX, y + 14, "If no: no model fits yet.", "q"))
            b.append(text(LX, y + 34, "Go back: find a funder,", "sub"))
            b.append(text(LX, y + 52, "or charge some users.", "sub"))
            bottom = max(bottom, y + 60)
    return svg(name, bottom + 4, "\n".join(b), "Which funding model? One flowchart", inline, W=WW)


DIAGRAMS = {name: (lambda inline, n=name, s=spec: render_tree(n, s, inline)) for name, spec in TREES.items()}
DIAGRAMS["ecosystem"] = lambda inline: ecosystem("ecosystem", inline)
DIAGRAMS["framework"] = lambda inline: framework("framework", inline)
DIAGRAMS["choose-flow"] = lambda inline: flowchart("choose-flow", inline)
DIAGRAMS["choose-flow-wide"] = lambda inline: flowchart_wide("choose-flow-wide", inline)

if __name__ == "__main__":
    pages = {p: p.read_text() for p in PAGES}
    for name, draw in DIAGRAMS.items():
        (HERE / f"{name}.svg").write_text(draw(False) + "\n")
        figure = f'<figure class="or-diagram" id="diagram-{name}" style="margin: 1.5rem 0">\n{draw(True)}\n</figure>'
        pattern = re.compile(rf'<figure class="or-diagram" id="diagram-{name}"[^>]*>.*?</figure>', re.S)
        hits = 0
        for p in pages:
            pages[p], n = pattern.subn(lambda m: figure, pages[p])
            hits += n
        print(f"{name}.svg written; inline copies updated: {hits}")
    for p, body in pages.items():
        p.write_text(body)
