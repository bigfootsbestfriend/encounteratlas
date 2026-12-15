"""Official government UFO file releases by country, as an SVG for Wikimedia Commons and /press/.

Data: data/ufo_releases.json. Plain SVG, system fonts, no scripts.
Run: python3 design/commons/ufo_releases_chart.py
Writes the SVG here and copies it to site/static/img/charts/.
"""
import collections
import json
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
NAME = 'Official_UFO_file_releases_by_country.svg'
MUTED, RED, INK, GRID = '#9DB7C9', '#C0392B', '#222222', '#DDDDDD'

NAMES = {
    'us': 'United States', 'gb': 'United Kingdom', 'ca': 'Canada', 'fr': 'France',
    'br': 'Brazil', 'cl': 'Chile', 'ar': 'Argentina', 'pe': 'Peru', 'mx': 'Mexico',
    'it': 'Italy', 'es': 'Spain', 'nz': 'New Zealand', 'au': 'Australia',
}

releases = json.load(open(os.path.join(ROOT, 'data', 'ufo_releases.json'), encoding='utf-8'))
counts = collections.Counter(r['country'] for r in releases)
rows = sorted(((cc, NAMES[cc], n) for cc, n in counts.items()), key=lambda t: (-t[2], t[1]))

total_releases = len(releases)
n_countries = len(rows)
assert total_releases == 52, f'expected 52 releases, got {total_releases}'
assert n_countries == 13, f'expected 13 countries, got {n_countries}'
assert counts['us'] == 37 and counts['gb'] == 3 and counts['ca'] == 2

W = 1000
L, R, T, B = 165, 55, 108, 52
RH = 32
BH = 21
H = T + n_countries * RH + B
pw = W - L - R
XMAX = 40


def x(v):
    return L + v / XMAX * pw


out = [
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="DejaVu Sans, Arial, sans-serif">',
    '<title>Official government UFO file releases by country</title>',
    f'<rect width="{W}" height="{H}" fill="#FFFFFF"/>',
    f'<text x="28" y="38" font-size="22" font-weight="bold" fill="{INK}">Official government UFO file releases by country</text>',
    f'<text x="28" y="64" font-size="14" fill="#555555">{total_releases} official releases across {n_countries} countries. United States ({counts["us"]}), United Kingdom ({counts["gb"]}), Canada ({counts["ca"]}) and 10 countries with 1 each.</text>',
]

for v in range(0, XMAX + 1, 5):
    out.append(f'<line x1="{x(v):.1f}" x2="{x(v):.1f}" y1="{T - 6}" y2="{H - B}" stroke="{GRID}" stroke-width="1"/>')
    out.append(f'<text x="{x(v):.1f}" y="{T - 13}" font-size="12" text-anchor="middle" fill="#555555">{v}</text>')

for i, (cc, name, val) in enumerate(rows):
    y = T + i * RH
    col = RED if i == 0 else MUTED
    bw = x(val) - L
    out.append(f'<text x="{L - 12}" y="{y + 16}" font-size="13" text-anchor="end" fill="{INK}">{name}</text>')
    out.append(f'<rect x="{L:.1f}" y="{y + 3}" width="{bw:.1f}" height="{BH}" fill="{col}"><title>{name}: {val} official {"release" if val == 1 else "releases"}</title></rect>')
    out.append(f'<text x="{L + bw + 8:.1f}" y="{y + 16}" font-size="12.5" fill="{RED if i == 0 else "#444444"}"{" font-weight=\"bold\"" if i == 0 else ""}>{val}</text>')

out.append(f'<line x1="{L}" x2="{L}" y1="{T - 6}" y2="{H - B}" stroke="{INK}" stroke-width="1.5"/>')
out.append(f'<text x="28" y="{H - 14}" font-size="11.5" fill="#666666">Source: Official government archives and agencies, listed at encounteratlas.com/ufo/releases/ (Encounter Atlas, CC BY-SA 4.0).</text>')
out.append('</svg>')

dest = os.path.join(HERE, NAME)
with open(dest, 'w', encoding='utf-8') as f:
    f.write('\n'.join(out) + '\n')
shutil.copy(dest, os.path.join(ROOT, 'site', 'static', 'img', 'charts', NAME))
print(f'{NAME}: total={total_releases}, countries={n_countries}, US={counts["us"]}, UK={counts["gb"]}, Canada={counts["ca"]}')
