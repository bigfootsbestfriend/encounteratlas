"""Project Blue Book: unidentified share of UFO sightings by year, 1947-1969 (US Air Force figures).

Source: US Air Force "UFO Fact Sheet" table "Total UFO sightings, 1947 - 1969" (public domain US government work).
Totals 12,618 sightings, 701 unidentified (5.6% overall). Plain SVG, system fonts, no scripts.
Run: python3 design/commons/blue_book_unidentified_share_chart.py
Writes the SVG here and copies it to site/static/img/charts/.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
NAME = 'Project_Blue_Book_unidentified_share_by_year_1947-1969.svg'
MUTED, RED, INK, GRID = '#9DB7C9', '#C0392B', '#222222', '#DDDDDD'

DATA = [
    (1947, 122, 12), (1948, 156, 7), (1949, 186, 22), (1950, 210, 27), (1951, 169, 22), (1952, 1501, 303),
    (1953, 509, 42), (1954, 487, 46), (1955, 545, 24), (1956, 670, 14), (1957, 1006, 14), (1958, 627, 10),
    (1959, 390, 12), (1960, 557, 14), (1961, 591, 13), (1962, 474, 15), (1963, 399, 14), (1964, 562, 19),
    (1965, 887, 16), (1966, 1112, 32), (1967, 937, 19), (1968, 375, 3), (1969, 146, 1),
]
tot_all = sum(d[1] for d in DATA)
unid_all = sum(d[2] for d in DATA)
assert tot_all == 12618 and unid_all == 701
overall_pct = unid_all / tot_all * 100.0
pcts = [(yr, tot, un, un / tot * 100.0) for yr, tot, un in DATA]

assert round(overall_pct, 1) == 5.6
assert round(pcts[5][3], 1) == 20.2
assert round(pcts[-1][3], 1) == 0.7

W, H = 1000, 580
L, R, T, B = 75, 35, 96, 78
pw, ph = W - L - R, H - T - B
YMAX = 25.0
slot = pw / len(DATA)
bw = slot * 0.72


def y(v):
    return T + ph - v / YMAX * ph


out = [
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="DejaVu Sans, Arial, sans-serif">',
    '<title>Project Blue Book: unidentified share of UFO sightings by year, 1947 to 1969</title>',
    f'<rect width="{W}" height="{H}" fill="#FFFFFF"/>',
    f'<text x="{L}" y="38" font-size="22" font-weight="bold" fill="{INK}">Project Blue Book: unidentified share by year, 1947-1969</text>',
    f'<text x="{L}" y="64" font-size="14" fill="#555555">Percent of {tot_all:,} US Air Force sightings left unidentified ({unid_all} total, {overall_pct:.1f}% overall). Peak: 20.2% in 1952; 0.7% in 1969.</text>',
]

for v in range(0, 26, 5):
    out.append(f'<line x1="{L}" x2="{W - R}" y1="{y(v):.1f}" y2="{y(v):.1f}" stroke="{GRID}" stroke-width="1"/>')
    out.append(f'<text x="{L - 10}" y="{y(v) + 5:.1f}" font-size="13" text-anchor="end" fill="#555555">{v}%</text>')

for i, (yr, tot, un, pct) in enumerate(pcts):
    x = L + i * slot + (slot - bw) / 2
    col = RED if yr == 1952 else MUTED
    out.append(f'<rect x="{x:.1f}" y="{y(pct):.1f}" width="{bw:.1f}" height="{y(0) - y(pct):.1f}" fill="{col}"><title>{yr}: {pct:.1f}% unidentified ({un} of {tot:,})</title></rect>')
    out.append(f'<text x="{x + bw / 2:.1f}" y="{y(pct) - 6:.1f}" font-size="10.5" text-anchor="middle" fill="{RED if yr == 1952 else "#444444"}"{" font-weight=\"bold\"" if yr == 1952 else ""}>{pct:.1f}%</text>')
    out.append(
        f'<text x="{x + bw / 2:.1f}" y="{y(0) + 18:.1f}" font-size="12" text-anchor="middle" fill="{INK}" '
        f'transform="rotate(-45 {x + bw / 2:.1f} {y(0) + 18:.1f})" dx="-8">{yr}</text>'
    )

# Dashed overall average line at 5.6%
avg_y = y(overall_pct)
out.append(f'<line x1="{L}" x2="{W - R}" y1="{avg_y:.1f}" y2="{avg_y:.1f}" stroke="{RED}" stroke-width="1.6" stroke-dasharray="6 4"/>')
out.append(f'<text x="{W - R - 4}" y="{avg_y - 8:.1f}" font-size="12.5" font-weight="bold" text-anchor="end" fill="{RED}">Overall average: {overall_pct:.1f}% (701 of 12,618)</text>')

# 1952 peak callout
x52 = L + 5 * slot + slot / 2
y52 = y(pcts[5][3])
out.append(f'<line x1="{x52 + bw / 2 + 4:.1f}" y1="{y52 + 12:.1f}" x2="{x52 + 80:.1f}" y2="{y52 + 12:.1f}" stroke="{RED}" stroke-width="1.2"/>')
out.append(f'<text x="{x52 + 86:.1f}" y="{y52 + 10:.1f}" font-size="12.5" font-weight="bold" fill="{RED}">1952 peak: 20.2%</text>')
out.append(f'<text x="{x52 + 86:.1f}" y="{y52 + 26:.1f}" font-size="11.5" fill="#555555">303 unidentified of 1,501 sightings</text>')

out.append(f'<line x1="{L}" x2="{W - R}" y1="{y(0):.1f}" y2="{y(0):.1f}" stroke="{INK}" stroke-width="1.5"/>')
out.append(f'<text x="{L}" y="{H - 12}" font-size="11.5" fill="#666666">Source: US Air Force "UFO Fact Sheet", via encounteratlas.com/ufo/blue-book/ (Encounter Atlas, CC BY-SA 4.0).</text>')
out.append('</svg>')

dest = os.path.join(HERE, NAME)
with open(dest, 'w', encoding='utf-8') as f:
    f.write('\n'.join(out) + '\n')
shutil.copy(dest, os.path.join(ROOT, 'site', 'static', 'img', 'charts', NAME))
print(f'{NAME}: total={tot_all}, unid={unid_all}, overall={overall_pct:.1f}%, 1952={pcts[5][3]:.1f}%, 1969={pcts[-1][3]:.1f}%')
