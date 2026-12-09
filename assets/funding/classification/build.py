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
PAGES = [HERE.parents[2] / "funding" / "choosing.md", HERE.parents[2] / "funding" / "terminology.md"]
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


def svg(name, height, body, title, inline):
    """Standalone file (inline=False) or the copy that goes in a page (inline=True)."""
    font = "inherit" if inline else FONT
    marker = (f'<defs><marker id="arrow-{name}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">'
              f'<path d="M1,1 L9,5 L1,9" {LINE}/></marker></defs>')
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {height}" width="100%" role="img" aria-label="{escape(title)}" '
        f'font-size="{FS}" style="font-family: {escape(font)}; max-width: {W}px; height: auto">\n'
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
        "root": {"q": "Is it acceptable to charge users for access, knowing some will go without?", "kids": [
            M(*MODEL["monopoly"], a="Yes, and you can keep non-payers out", sub="Fees pay for the first copy. Access is closed."),
            {"a": "For some users or uses, not others", "note": "A mix: monopoly rights for those who pay, plus one of the open models below."},
            {"a": "No: the good must be open", "q": "Where can the money for the first copy come from?", "kids": [
                M(*MODEL["mandating"], a="None is needed: the good already exists in others’ hands and an authority can require that it is shared", rare=True),
                {"a": "A funder: government, philanthropy or a club of users", "note": "Grants, prizes or remuneration rights. Go to tree 2."},
                {"a": "No funder", "note": "Complementary goods and services, or commons-based peer production. Go to tree 3."},
            ]},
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


DIAGRAMS = {name: (lambda inline, n=name, s=spec: render_tree(n, s, inline)) for name, spec in TREES.items()}
DIAGRAMS["ecosystem"] = lambda inline: ecosystem("ecosystem", inline)
DIAGRAMS["framework"] = lambda inline: framework("framework", inline)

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
