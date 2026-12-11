#!/usr/bin/env python3
"""Generate the money-flow pairs (today and open) for /open-world (music), /funding/areas/software and /open-search, plus the three-sided platform picture for /open-search."""
import sys, os

INK = "var(--or-ink, #1c1b19)"
MUTED = "var(--or-muted, #77736a)"
ACCENT = "var(--or-accent, #f8d858)"
RED = "var(--or-accent-2, #b3311f)"
FILL = "var(--or-diagram-fill, none)"
SAMEFILL = "rgba(119, 115, 106, 0.16)"

W = 480
LX, LW = 10, 205      # left column
RX, RW = 265, 205     # right column
H = 62
ROWS = [36, 180, 324, 468]


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


class D:
    def __init__(self, pid, label, height):
        self.pid, self.label, self.h = pid, label, height
        self.out = []

    def box(self, x, y, w, title, sub, kind="ink"):
        stroke, fill, dash, tcol = INK, FILL, "", INK
        if kind == "same":
            stroke, fill = MUTED, SAMEFILL
        elif kind == "new":
            fill = ACCENT
        elif kind == "closed":
            stroke, tcol, dash = RED, RED, ' stroke-dasharray="5 4"'
        self.out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{H}" rx="3" fill="{fill}" stroke="{stroke}" stroke-width="1.5"{dash}/>')
        cx = x + w / 2
        self.out.append(f'<text x="{cx}" y="{y+26}" fill="{tcol}" font-size="17" font-weight="700" text-anchor="middle">{esc(title)}</text>')
        self.out.append(f'<text x="{cx}" y="{y+47}" fill="{INK if kind != "closed" else RED}" font-size="15" text-anchor="middle">{esc(sub)}</text>')

    def tag(self, x, y, text, anchor="start", col=None):
        self.out.append(f'<text x="{x}" y="{y}" fill="{col or MUTED}" font-size="15" font-style="italic" text-anchor="{anchor}">{esc(text)}</text>')

    def arrow(self, pts, kind="money", labels=(), lx=0, ly=0, anchor="start", bar=False):
        d = "M" + " L".join(f"{a},{b}" for a, b in pts)
        if kind == "money":
            st = f'stroke="{INK}" stroke-width="2.25"'
            mk = f'marker-end="url(#{self.pid}-m)"'
            col = INK
        else:
            st = f'stroke="{MUTED}" stroke-width="1.75" stroke-dasharray="6 5"'
            mk = "" if bar else f'marker-end="url(#{self.pid}-a)"'
            col = MUTED
        self.out.append(f'<path d="{d}" fill="none" {st} stroke-linecap="round" stroke-linejoin="round" {mk}/>')
        if bar:
            (x, y) = pts[-1]
            self.out.append(f'<path d="M{x-11},{y} L{x+11},{y}" stroke="{RED}" stroke-width="3" stroke-linecap="round"/>')
        for i, t in enumerate(labels):
            w = "600" if kind == "money" else "400"
            self.out.append(f'<text x="{lx}" y="{ly + i*18}" fill="{col}" font-size="15" font-weight="{w}" text-anchor="{anchor}">{esc(t)}</text>')

    def legend(self, y, items):
        self.out.append(f'<line x1="10" y1="{y-22}" x2="470" y2="{y-22}" stroke="{MUTED}" stroke-width="0.75" opacity="0.5"/>')
        x = 10
        for kind, text in items:
            if kind == "money":
                self.out.append(f'<path d="M{x},{y-5} L{x+30},{y-5}" stroke="{INK}" stroke-width="2.25" marker-end="url(#{self.pid}-m)"/>')
                x += 38
            elif kind == "access":
                self.out.append(f'<path d="M{x},{y-5} L{x+30},{y-5}" stroke="{MUTED}" stroke-width="1.75" stroke-dasharray="6 5" marker-end="url(#{self.pid}-a)"/>')
                x += 38
            elif kind == "same":
                self.out.append(f'<rect x="{x}" y="{y-14}" width="22" height="16" rx="2" fill="{SAMEFILL}" stroke="{MUTED}" stroke-width="1.5"/>')
                x += 28
            elif kind == "new":
                self.out.append(f'<rect x="{x}" y="{y-14}" width="22" height="16" rx="2" fill="{ACCENT}" stroke="{INK}" stroke-width="1.5"/>')
                x += 28
            self.out.append(f'<text x="{x}" y="{y}" fill="{INK}" font-size="15">{esc(text)}</text>')
            x += 7.6 * len(text) + 16

    def svg(self, standalone=False):
        m = (f'<defs><marker id="{self.pid}-m" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M1,1 L9,5 L1,9" fill="none" stroke="{INK}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></marker>'
             f'<marker id="{self.pid}-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M1,1 L9,5 L1,9" fill="none" stroke="{MUTED}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></marker></defs>')
        ns = ' xmlns="http://www.w3.org/2000/svg"'
        size = f' width="{W}" height="{self.h}"' if standalone else ' width="100%"'
        style = "font-family: -apple-system, 'Segoe UI', Helvetica, Arial, sans-serif" if standalone else "font-family: inherit; max-width: 480px; min-width: 0; height: auto"
        bg = f'<rect width="{W}" height="{self.h}" fill="#fffdf7"/>' if standalone else ""
        return (f'<svg{ns} viewBox="0 0 {W} {self.h}"{size} role="img" aria-label="{esc(self.label)}" style="{style}">'
                + m + bg + "".join(self.out) + "</svg>")


def colc(x, w):
    return x + w / 2


def music(open_):
    pid = "ow-music-open" if open_ else "ow-music-today"
    if open_:
        label = ("Music in an open world. Everyone pays a small levy, through taxes, into a remuneration fund, "
                 "which pays artists and labels by plays. Arts grants from taxpayers carry on as today. The music is open to everyone, through any service.")
    else:
        label = ("Music today. Listeners pay a proprietary platform such as Spotify a subscription of about ten euros a month; the platform pays royalties to the artists and labels who own the copyright. "
                 "Taxpayers also fund arts grants. Subscribers can listen; everyone else is shut out.")
    d = D(pid, label, 586)
    r1, r2, r3, r4 = ROWS
    lc, rc = colc(LX, LW), colc(RX, RW)
    # row labels
    d.tag(LX, r1 - 12, "Where the money comes from")
    d.tag(LX, r4 - 12, "Who listens")
    # row 1
    if open_:
        d.box(LX, r1, LW, "Everyone", "as taxpayers", "same")
    else:
        d.box(LX, r1, LW, "Listeners", "who subscribe", "same")
    d.box(RX, r1, RW, "Taxpayers", "through the state", "same")
    # row 2
    if open_:
        d.box(LX, r2, LW, "Remuneration fund", "an independent fund", "new")
    else:
        d.box(LX, r2, LW, "Proprietary platform", "e.g. Spotify")
    d.box(RX, r2, RW, "Arts grants", "e.g. the Arts Council", "same")
    # row 3 (wide)
    if open_:
        d.box(LX, r3, 460, "Artists and labels", "hold remuneration rights, not copyright", "same")
    else:
        d.box(LX, r3, 460, "Artists and labels", "hold copyright: a monopoly right", "same")
    # money arrows
    if open_:
        d.arrow([(lc, r1 + H), (lc, r2 - 2)], "money", ["levy, about 85¢", "a month per adult"], lc + 10, r1 + H + 32)
        d.arrow([(lc, r2 + H), (lc, r3 - 2)], "money", ["shared out", "by plays"], lc + 10, r2 + H + 32)
    else:
        d.arrow([(lc, r1 + H), (lc, r2 - 2)], "money", ["subscription,", "about €10 a month"], lc + 10, r1 + H + 32)
        d.arrow([(lc, r2 + H), (lc, r3 - 2)], "money", ["royalties"], lc + 10, r2 + H + 32)
    d.arrow([(rc, r1 + H), (rc, r2 - 2)], "money", ["taxes"], rc + 10, r1 + H + 42)
    d.arrow([(rc, r2 + H), (rc, r3 - 2)], "money", ["grants,", "up front"], rc + 10, r2 + H + 32)
    # row 4
    if open_:
        d.box(LX, r4, 460, "Everyone", "listen and share, through any service", "new")
        d.arrow([(240, r3 + H), (240, r4 - 2)], "access", ["open to all"], 250, r3 + H + 42)
    else:
        d.box(LX, r4, LW, "Subscribers", "can listen")
        d.box(RX, r4, RW, "Everyone else", "cannot or will not pay", "closed")
        d.arrow([(lc, r3 + H), (lc, r4 - 2)], "access", ["if you pay"], lc + 10, r3 + H + 42)
        d.arrow([(rc, r3 + H), (rc, r4 - 14)], "access", ["shut out"], rc + 10, r3 + H + 42, bar=True)
    d.legend(572, [("money", "money"), ("access", "the music"), ("same", "same in both"), ("new", "new")])
    return d


def software(open_):
    pid = "ow-software-open" if open_ else "ow-software-today"
    if open_:
        label = ("Software in an open world. Everyone pays a common payment, through taxes, into a remuneration fund, which pays software firms and developers by how much their software is used. "
                 "Public funding carries on as today. The software is open: everyone can use, copy and build on it.")
    else:
        label = ("Software today. Users pay the software firm that owns the copyright a licence or subscription, at a price the owner sets. "
                 "Taxpayers also pay for some software through public funding. Those who pay can use the software; everyone else is shut out.")
    d = D(pid, label, 586)
    r1, r2, r3, r4 = ROWS
    lc, rc = colc(LX, LW), colc(RX, RW)
    d.tag(LX, r1 - 12, "Where the money comes from")
    d.tag(LX, r4 - 12, "Who uses it")
    if open_:
        d.box(LX, r1, LW, "Everyone", "a common payment", "same")
        d.box(LX, r2, LW, "Remuneration fund", "an independent fund", "new")
        d.arrow([(lc, r1 + H), (lc, r2 - 2)], "money", ["through taxes", "or a levy"], lc + 10, r1 + H + 32)
        d.arrow([(lc, r2 + H), (lc, r3 - 2)], "money", ["shared out", "by use"], lc + 10, r2 + H + 32)
        d.box(LX, r3, 460, "Software firms and developers", "hold remuneration rights, not copyright", "same")
    else:
        d.box(LX, r1, LW, "Users", "people, firms, governments", "same")
        d.arrow([(lc, r1 + H), (lc, r3 - 2)], "money", ["licence or", "subscription,", "at the owner's", "price"], lc + 10, r1 + H + 62)
        d.box(LX, r3, 460, "Software firms and developers", "hold copyright: a monopoly right", "same")
    d.box(RX, r1, RW, "Taxpayers", "through the state", "same")
    d.box(RX, r2, RW, "Public funding", "grants and contracts", "same")
    d.arrow([(rc, r1 + H), (rc, r2 - 2)], "money", ["taxes"], rc + 10, r1 + H + 42)
    d.arrow([(rc, r2 + H), (rc, r3 - 2)], "money", ["paid", "up front"], rc + 10, r2 + H + 32)
    if open_:
        d.box(LX, r4, 460, "Everyone", "use, copy and build on it", "new")
        d.arrow([(240, r3 + H), (240, r4 - 2)], "access", ["open to all"], 250, r3 + H + 42)
    else:
        d.box(LX, r4, LW, "Those who pay", "can use it")
        d.box(RX, r4, RW, "Everyone else", "cannot or will not pay", "closed")
        d.arrow([(lc, r3 + H), (lc, r4 - 2)], "access", ["if you pay"], lc + 10, r3 + H + 42)
        d.arrow([(rc, r3 + H), (rc, r4 - 14)], "access", ["shut out"], rc + 10, r3 + H + 42, bar=True)
    d.legend(572, [("money", "money"), ("access", "the software"), ("same", "same in both"), ("new", "new")])
    return d


def search(open_):
    pid = "ow-search-open" if open_ else "ow-search-today"
    if open_:
        label = ("Search in an open world. Advertisers pay search services, of which there are many, competing, each running its own servers. A common payment, through taxes or a levy, goes into a remuneration fund, "
                 "which pays those who write the search algorithms and software by how much they are used. The algorithms and software are open: anyone can use and build on them.")
    else:
        label = ("Search today. Advertisers pay Google, the dominant search service, for clicks, and pass the cost on to everyone in higher prices. Google keeps the money in-house. Its search algorithms and software are proprietary and mainly secret: "
                 "only Google can use them; rivals, developers and everyone else are shut out.")
    d = D(pid, label, 586)
    r1, r2, r3, r4 = ROWS
    lc, rc = colc(LX, LW), colc(RX, RW)
    d.tag(LX, r1 - 12, "Where the money comes from")
    d.tag(LX, r4 - 12, "Who can use it")
    d.box(LX, r1, LW, "Advertisers", "pass the cost on in prices", "same")
    if open_:
        d.box(RX, r1, RW, "Everyone", "a common payment", "same")
        d.box(RX, r2, RW, "Remuneration fund", "an independent fund", "new")
        d.arrow([(rc, r1 + H), (rc, r2 - 2)], "money", ["taxes or", "a levy"], rc + 10, r1 + H + 32)
        d.arrow([(rc, r2 + H), (rc, r3 - 2)], "money", ["shared out", "by use"], rc + 10, r2 + H + 32)
        d.box(LX, r2, LW, "Search services", "many, competing", "new")
        d.arrow([(lc, r1 + H), (lc, r2 - 2)], "money", ["pay for clicks"], lc + 10, r1 + H + 42)
        d.box(LX, r3, 460, "Those who write the algorithms and software", "hold remuneration rights; the code is open")
        d.box(LX, r4, 460, "Anyone", "run a search service, or build on it", "new")
        d.arrow([(240, r3 + H), (240, r4 - 2)], "access", ["open to all"], 250, r3 + H + 42)
    else:
        d.box(RX, r1, RW, "Everyone", "pays through higher prices", "same")
        d.box(LX, r2, LW, "Google", "the dominant search service")
        d.arrow([(lc, r1 + H), (lc, r2 - 2)], "money", ["pay for clicks"], lc + 10, r1 + H + 42)
        d.arrow([(lc, r2 + H), (lc, r3 - 2)], "money", ["kept in-house"], lc + 10, r2 + H + 42)
        d.box(LX, r3, 460, "Google's algorithms and software", "proprietary and mainly secret")
        d.box(LX, r4, LW, "Only Google", "can use them")
        d.box(RX, r4, RW, "Everyone else", "rivals, developers, you", "closed")
        d.arrow([(lc, r3 + H), (lc, r4 - 2)], "access", ["its own"], lc + 10, r3 + H + 42)
        d.arrow([(rc, r3 + H), (rc, r4 - 14)], "access", ["shut out"], rc + 10, r3 + H + 42, bar=True)
    d.legend(572, [("money", "money"), ("access", "the code"), ("same", "same in both"), ("new", "new")])
    return d


def icon(d, kind, x, y, col=None):
    """Small line icon centred on (x, y): dollar, eye, doc, person, lens."""
    c = col or INK
    st = f'fill="none" stroke="{c}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"'
    if kind == "dollar":
        d.out.append(f'<circle cx="{x}" cy="{y}" r="9.5" {st}/><text x="{x}" y="{y+4.5}" fill="{c}" font-size="13" font-weight="700" text-anchor="middle">$</text>')
    elif kind == "eye":
        d.out.append(f'<path d="M{x-11},{y} Q{x},{y-10} {x+11},{y} Q{x},{y+10} {x-11},{y} Z" {st}/><circle cx="{x}" cy="{y}" r="3.2" fill="{c}"/>')
    elif kind == "doc":
        d.out.append(f'<path d="M{x-7},{y-10} L{x+2},{y-10} L{x+7},{y-5} L{x+7},{y+10} L{x-7},{y+10} Z M{x+2},{y-10} L{x+2},{y-5} L{x+7},{y-5} M{x-3.5},{y} L{x+3.5},{y} M{x-3.5},{y+4.5} L{x+3.5},{y+4.5}" {st}/>')
    elif kind == "person":
        d.out.append(f'<circle cx="{x}" cy="{y-5}" r="4" {st}/><path d="M{x-8},{y+10} Q{x-8},{y+1} {x},{y+1} Q{x+8},{y+1} {x+8},{y+10}" {st}/>')
    elif kind == "lens":
        d.out.append(f'<circle cx="{x-2}" cy="{y-2}" r="6" {st}/><path d="M{x+2.5},{y+2.5} L{x+8},{y+8}" {st}/>')


def search_platform(_=None):
    label = ("How search works: a three-sided platform, with the search engine in the middle. Content providers (websites, publishers, shops) give pages and get visitors. Users give their attention and get results. "
             "Advertisers, at the side, pay for clicks and get the users' attention. Only the advertisers pay money.")
    d = D("ow-search-platform", label, 448)
    r1, r2, r3 = ROWS[:3]
    MX, MW = 40, 220
    xl, xr = MX + 70, MX + 150
    AX, AW = 350, 120
    d.tag(LX, r1 - 12, "Three sides, one platform in the middle")
    d.box(MX, r1, MW, "Content providers", "websites, publishers, shops")
    d.box(MX, r2, MW, "Search engine", "crawls, indexes, ranks")
    d.box(MX, r3, MW, "Users", "search for free")
    d.box(AX, r2, AW, "Advertisers", "buy attention")
    # content <-> engine
    m1 = (r1 + H + r2) / 2
    d.arrow([(xl, r1 + H), (xl, r2 - 2)], "access", ["pages"], xl - 32, m1 + 5, anchor="end")
    icon(d, "doc", xl - 17, m1, MUTED)
    d.arrow([(xr, r2), (xr, r1 + H + 2)], "access", ["visitors"], xr + 32, m1 + 5)
    icon(d, "person", xr + 17, m1, MUTED)
    # engine <-> users
    m2 = (r2 + H + r3) / 2
    d.arrow([(xl, r2 + H), (xl, r3 - 2)], "access", ["results"], xl - 32, m2 + 5, anchor="end")
    icon(d, "lens", xl - 17, m2, MUTED)
    d.arrow([(xr, r3), (xr, r2 + H + 2)], "access", ["attention"], xr + 32, m2 + 5)
    icon(d, "eye", xr + 17, m2, MUTED)
    # advertisers <-> engine
    d.arrow([(AX, r2 + 18), (MX + MW + 2, r2 + 18)], "money", ["pay for clicks"], 300, r2 - 10)
    icon(d, "dollar", 284, r2 - 15)
    d.arrow([(MX + MW, r2 + 44), (AX - 2, r2 + 44)], "access", ["attention"], 300, r2 + H + 22)
    icon(d, "eye", 284, r2 + H + 17, MUTED)
    d.legend(434, [("money", "money"), ("access", "no money changes hands")])
    return d


if __name__ == "__main__":
    outdir = sys.argv[1]
    os.makedirs(outdir, exist_ok=True)
    for fn, open_, name in [(music, False, "music-today"), (music, True, "music-open"), (software, False, "software-today"), (software, True, "software-open"), (search, False, "search-today"), (search, True, "search-open"), (search_platform, None, "search-platform")]:
        d = fn(open_)
        with open(os.path.join(outdir, name + ".svg"), "w") as f:
            f.write(d.svg(standalone=True) + "\n")
        with open(os.path.join(outdir, name + ".inline.html"), "w") as f:
            f.write(d.svg(standalone=False) + "\n")
