#!/usr/bin/env python3
"""Write risk-bands.svg: the 2020 general's contests at or under each risk level, uniform against
style-based.

Written 2026-12-04 for the EVT/WOTE 2026 talk's slide comparing Colorado's current uniform
sampling with the style-based sampling we recommend, at about the same number of cards. The
numbers are copied in from our analysis (not yet published):

* Uniform, as audited: every contested contest of the 2020 general (560), at its last round,
  with the discrepancies found; targeted contests as CORLA sized them, the rest opportunistic
  risk levels. 8,306 cards examined.
* Style-based: the analysis's consistent-sampling measure (auditcenter_analyze
  consistent_opportunistic, scripts/consistent_opportunistic_bands.py), simulated from the 2020
  CVRs: John Caron's strawman state contests sampled at fixed rates sized for 3%, plus up to 100
  cards per county, allocated by raising its local contests' sampling thresholds, cheapest first;
  every card drawn by one public ticket order; 7,700 cards expected; risks over 20 trials. Each contest's risk uses only its equal-probability sample: its
  cards whose tickets fall below the lowest sampling threshold of any of its cards. Shown at
  Colorado's historical discrepancy rates.

Colours are Okabe-Ito blue and orange, readable with red-green colour blindness, and every bar
is labelled with its count. Standard library only.
"""

from pathlib import Path

BANDS = ["At or under 3%", "At or under 10%", "At or under 20%", "At or under 50%"]
SERIES = [  # name, colour, counts per band
    ("Uniform, as audited: 8,306 cards", "#0072B2", [317, 377, 388, 412]),
    ("Style-based: 7,700 cards", "#E69F00", [300, 432, 464, 501]),
]

W, H = 760, 440
LEFT, RIGHT, TOP, BOTTOM = 70, 30, 100, 60
plot_w, plot_h = W - LEFT - RIGHT, H - TOP - BOTTOM
top_value = 560
group = plot_w / len(BANDS)
bar_w = group * 0.36


def y(v: float) -> float:
    return TOP + plot_h * (1 - v / top_value)


parts = [
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
    'font-family="Helvetica, Arial, sans-serif">',
    f'<text x="{LEFT}" y="28" font-size="20" font-weight="bold">2020 general: 560 contested '
    'contests at or under each risk level</text>',
]
lx = LEFT
for name, colour, _ in SERIES:
    parts.append(f'<rect x="{lx}" y="44" width="16" height="16" fill="{colour}"/>')
    parts.append(f'<text x="{lx + 22}" y="58" font-size="16">{name}</text>')
    lx += 22 + len(name) * 8.6 + 28
for v in range(0, top_value + 1, 140):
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
    assert counts == sorted(counts) and counts[-1] <= 560, (name, counts)
print("wrote risk-bands.svg")
