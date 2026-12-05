#!/usr/bin/env python3
"""Write risk-bands.svg: the 2020 general's contests by risk level, uniform against style-based.

Written 2026-12-04 for the EVT/WOTE 2026 talk's slide comparing Colorado's current uniform
sampling with the style-based sampling we recommend, at about the same number of cards. The
numbers are copied in from our analysis (not yet published):

* Uniform, as audited: every contested contest of the 2020 general (560), at its last round,
  with the discrepancies found; targeted contests as CORLA sized them, the rest opportunistic
  risk levels. 8,306 cards examined.
* Style-based: the analysis's stylish_all_contests "Pass B" at 3% (John Caron's strawman state
  contests sized at 3%, then up to 100 cards per county for its other contests), simulated from
  the 2020 CVRs with CORLA's seed: 8,115 cards. Shown at Colorado's historical discrepancy
  rates; the three contests Colorado would recount, which Pass B does not size, are given the
  risk the cards landing on them give (scripts/stylish_pass_b_counties.py).

Colours are Okabe-Ito blue and orange, readable with red-green colour blindness, and every bar
is labelled with its count. Standard library only.
"""

from pathlib import Path

BANDS = ["At or under 3%", "3% to 10%", "10% to 50%", "Over 50%"]
SERIES = [  # name, colour, counts per band
    ("Uniform, as audited: 8,306 cards", "#0072B2", [317, 60, 35, 148]),
    ("Style-based: 8,115 cards", "#E69F00", [334, 101, 73, 52]),
]

W, H = 760, 440
LEFT, RIGHT, TOP, BOTTOM = 70, 30, 100, 60
plot_w, plot_h = W - LEFT - RIGHT, H - TOP - BOTTOM
top_value = 400
group = plot_w / len(BANDS)
bar_w = group * 0.36


def y(v: float) -> float:
    return TOP + plot_h * (1 - v / top_value)


parts = [
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
    'font-family="Helvetica, Arial, sans-serif">',
    f'<text x="{LEFT}" y="28" font-size="20" font-weight="bold">2020 general: 560 contested '
    'contests by risk level</text>',
]
lx = LEFT
for name, colour, _ in SERIES:
    parts.append(f'<rect x="{lx}" y="44" width="16" height="16" fill="{colour}"/>')
    parts.append(f'<text x="{lx + 22}" y="58" font-size="16">{name}</text>')
    lx += 22 + len(name) * 8.6 + 28
for v in range(0, top_value + 1, 100):
    parts.append(f'<line x1="{LEFT}" x2="{W - RIGHT}" y1="{y(v):.1f}" y2="{y(v):.1f}" stroke="#dddddd"/>')
    parts.append(f'<text x="{LEFT - 8}" y="{y(v) + 6:.1f}" font-size="18" text-anchor="end">{v}</text>')
for i, band in enumerate(BANDS):
    x0 = LEFT + i * group + (group - 2 * bar_w) / 2
    for j, (_, colour, counts) in enumerate(SERIES):
        v = counts[i]
        x = x0 + j * bar_w
        parts.append(f'<rect x="{x:.1f}" y="{y(v):.1f}" width="{bar_w:.1f}" height="{y(0) - y(v):.1f}" fill="{colour}"/>')
        parts.append(f'<text x="{x + bar_w / 2:.1f}" y="{y(v) - 7:.1f}" font-size="18" text-anchor="middle">{v}</text>')
    parts.append(f'<text x="{LEFT + i * group + group / 2:.1f}" y="{TOP + plot_h + 28}" font-size="18" '
                 f'text-anchor="middle">{band}</text>')
parts.append("</svg>")
Path(__file__).with_name("risk-bands.svg").write_text("\n".join(parts) + "\n", encoding="utf-8")
for name, _, counts in SERIES:
    assert sum(counts) == 560, (name, sum(counts))
print("wrote risk-bands.svg")
