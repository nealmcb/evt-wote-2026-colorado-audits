#!/usr/bin/env python3
"""Write sample-sizes.svg and sample-sizes-by-county.svg from cards-examined.csv.

Written 2026-12-04 for the EVT/WOTE 2026 talk: ballot cards examined in every Colorado
risk-limiting audit since 2017, statewide (a bar per audit) and county by county (a grid of
counties by audits, shaded by cards examined). cards-examined.csv is written by our analysis's
``auditcenter_analyze.cards_examined`` (not yet published), whose docstring gives the sources:
distinct cards in CORLA's comparison exports from 2019 on; the county final reports' per-round
cards audited, summed, for 2017 and 2018; the 2024 primaries from the mirror's comparison files
(the 2024 state primary's round 1 only). Colours: Okabe-Ito blue, orange and sky for the
election types, a single-hue blue scale for the grid; readable with red-green colour blindness,
with every bar and cell labelled. Standard library only.

    python3 make_sample_size_charts.py
"""

import csv
import math
from collections import OrderedDict, defaultdict
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
TYPE_COLOURS = [  # (election type, colour): dark, mid and light, told apart by lightness too
    ("General", "#0072B2"),
    ("Primary", "#E69F00"),
    ("Coordinated (odd years)", "#56B4E9"),
]


def kind(label: str) -> str:
    if "general" in label:
        return "General"
    if "primary" in label:
        return "Primary"
    return "Coordinated (odd years)"


def load():
    audits = OrderedDict()  # label -> key
    cards = defaultdict(dict)  # county -> label -> cards
    manifest = defaultdict(dict)
    with open(HERE / "cards-examined.csv", newline="") as f:
        for r in csv.DictReader(f):
            audits.setdefault(r["label"], r["election"])
            cards[r["county"]][r["label"]] = int(r["cards_examined"])
            if r["manifest_cards"]:
                manifest[r["county"]][r["label"]] = int(r["manifest_cards"])
    return audits, cards, manifest


def bar_chart(audits, cards) -> str:
    totals = OrderedDict((a, sum(c.get(a, 0) for c in cards.values())) for a in audits)
    W, H = 900, 420
    LEFT, RIGHT, TOP, BOTTOM = 70, 20, 80, 60
    plot_w, plot_h = W - LEFT - RIGHT, H - TOP - BOTTOM
    top = 10000
    step = plot_w / len(totals)
    bw = step * 0.78

    def y(v):
        return TOP + plot_h * (1 - v / top)

    p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
         'font-family="Helvetica, Arial, sans-serif">',
         f'<text x="{LEFT}" y="28" font-size="20" font-weight="bold">Ballot cards examined '
         'in each Colorado risk-limiting audit</text>']
    lx = LEFT
    for name, colour in TYPE_COLOURS:
        p.append(f'<rect x="{lx}" y="44" width="16" height="16" fill="{colour}"/>')
        p.append(f'<text x="{lx + 22}" y="58" font-size="16">{name}</text>')
        lx += 22 + len(name) * 8.4 + 30
    for v in range(0, top + 1, 2000):
        p.append(f'<line x1="{LEFT}" x2="{W - RIGHT}" y1="{y(v):.1f}" y2="{y(v):.1f}" stroke="#dddddd"/>')
        p.append(f'<text x="{LEFT - 8}" y="{y(v) + 6:.1f}" font-size="18" text-anchor="end">{v:,}</text>')
    colour = dict(TYPE_COLOURS)
    for i, (label, v) in enumerate(totals.items()):
        x = LEFT + i * step + (step - bw) / 2
        p.append(f'<rect x="{x:.1f}" y="{y(v):.1f}" width="{bw:.1f}" height="{y(0) - y(v):.1f}" '
                 f'fill="{colour[kind(label)]}"><title>{escape(label)}: {v:,} cards</title></rect>')
        p.append(f'<text x="{x + bw / 2:.1f}" y="{y(v) - 6:.1f}" font-size="14" '
                 f'text-anchor="middle">{v:,}</text>')
        year, _, rest = label.partition(" ")
        short = {"general": "general", "primary": "primary", "pres. primary": "pres."}.get(rest, "")
        for k, line in enumerate((year, short)):
            if line:
                p.append(f'<text x="{x + bw / 2:.1f}" y="{TOP + plot_h + 20 + 16 * k}" font-size="13" '
                         f'text-anchor="middle">{line}</text>')
    p.append("</svg>")
    return "\n".join(p) + "\n"


def shade(v: int, vmax: int) -> tuple[str, str]:
    """Light-to-dark single-hue blue on a log scale; text colour for contrast."""
    t = math.log10(v) / math.log10(vmax) if v > 1 else 0.0
    light, dark = (222, 235, 247), (8, 48, 107)
    rgb = tuple(round(a + (b - a) * t) for a, b in zip(light, dark))
    return "#%02x%02x%02x" % rgb, ("white" if t > 0.55 else "black")


def grid(audits, cards, manifest) -> str:
    labels = list(audits)
    # Counties by size: their largest manifest in any audit with one.
    size = {c: max(manifest[c].values(), default=0) for c in cards}
    counties = sorted(cards, key=lambda c: -size[c])
    vmax = max(v for c in cards.values() for v in c.values())
    cw, ch = 50, 15
    LEFT, TOP = 110, 250
    AVG_X = LEFT + cw * len(labels) + 10  # the averages column
    W = AVG_X + cw + 20
    H = TOP + ch * len(counties) + 110
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
         'font-family="Helvetica, Arial, sans-serif">',
         '<text x="10" y="42" font-size="36" font-weight="bold">Cards examined, by county and audit</text>']
    # The key: swatches for round numbers on the log scale, and one for "not in the data".
    kx, ky, sw = 10, 70, 62
    p.append(f'<text x="{kx}" y="{ky + 26}" font-size="22">Cards:</text>')
    kx += 80
    for v in (1, 10, 30, 100, 300, 1000, vmax):
        fill, ink = shade(v, vmax)
        p.append(f'<rect x="{kx}" y="{ky}" width="{sw}" height="36" fill="{fill}"/>')
        p.append(f'<text x="{kx + sw / 2}" y="{ky + 26}" font-size="20" text-anchor="middle" '
                 f'fill="{ink}">{v:,}</text>')
        kx += sw + 4
    kx += 20
    p.append(f'<rect x="{kx}" y="{ky}" width="{sw}" height="36" fill="#f2f2f2" stroke="#bbbbbb"/>')
    p.append(f'<text x="{kx + sw + 8}" y="{ky + 26}" font-size="22">not in that audit\'s data</text>')
    p.append(f'<text x="10" y="{ky + 66}" font-size="18">Counties largest first; darker = more cards '
             '(log scale)</text>')
    for j, label in enumerate(labels):
        x = LEFT + j * cw + cw / 2
        p.append(f'<text transform="translate({x:.1f},{TOP - 6}) rotate(-60)" font-size="12">'
                 f'{escape(label)}</text>')
    p.append(f'<text transform="translate({AVG_X + cw / 2:.1f},{TOP - 6}) rotate(-60)" font-size="12" '
             'font-weight="bold">Average</text>')
    for i, county in enumerate(counties):
        y0 = TOP + i * ch
        present = list(cards[county].values())
        avg = sum(present) / len(present)
        p.append(f'<text x="{AVG_X + cw / 2:.1f}" y="{y0 + ch - 4}" font-size="10" font-weight="bold" '
                 f'text-anchor="middle"><title>{escape(county)}: mean of {len(present)} audits</title>'
                 f'{avg:,.0f}</text>')
        p.append(f'<text x="{LEFT - 6}" y="{y0 + ch - 4}" font-size="11" text-anchor="end">'
                 f'{escape(county)}</text>')
        for j, label in enumerate(labels):
            x0 = LEFT + j * cw
            v = cards[county].get(label)
            if v is None:
                p.append(f'<rect x="{x0}" y="{y0}" width="{cw - 1}" height="{ch - 1}" fill="#f2f2f2"/>')
                continue
            fill, ink = shade(v, vmax)
            m = manifest[county].get(label)
            rate = f", {v / m:.1%} of {m:,} cards" if m else ""
            p.append(f'<rect x="{x0}" y="{y0}" width="{cw - 1}" height="{ch - 1}" fill="{fill}">'
                     f'<title>{escape(county)}, {escape(label)}: {v:,} cards{rate}</title></rect>')
            p.append(f'<text x="{x0 + cw / 2:.1f}" y="{y0 + ch - 4}" font-size="10" '
                     f'text-anchor="middle" fill="{ink}">{v:,}</text>')
    yt = TOP + ch * len(counties) + 18
    p.append(f'<text x="{LEFT - 6}" y="{yt}" font-size="11" font-weight="bold" text-anchor="end">Total</text>')
    for j, label in enumerate(labels):
        tot = sum(c.get(label, 0) for c in cards.values())
        p.append(f'<text x="{LEFT + j * cw + cw / 2:.1f}" y="{yt}" font-size="10" font-weight="bold" '
                 f'text-anchor="middle">{tot:,}</text>')
    totals = [sum(c.get(label, 0) for c in cards.values()) for label in labels]
    p.append(f'<text x="{AVG_X + cw / 2:.1f}" y="{yt}" font-size="10" font-weight="bold" '
             f'text-anchor="middle">{sum(totals) / len(totals):,.0f}</text>')
    p.append(f'<text x="10" y="{yt + 32}" font-size="15">Average: mean over the audits a county '
             'appears in; under Total, the mean statewide total.</text>')
    p.append(f'<text x="10" y="{yt + 52}" font-size="15">2017-2018: cards audited per round, '
             'summed. 2024 primary: round 1 only.</text>')
    p.append("</svg>")
    return "\n".join(p) + "\n"


if __name__ == "__main__":
    audits, cards, manifest = load()
    (HERE / "sample-sizes.svg").write_text(bar_chart(audits, cards), encoding="utf-8")
    (HERE / "sample-sizes-by-county.svg").write_text(grid(audits, cards, manifest), encoding="utf-8")
    print(f"wrote sample-sizes.svg and sample-sizes-by-county.svg: {len(audits)} audits, "
          f"{len(cards)} counties")
