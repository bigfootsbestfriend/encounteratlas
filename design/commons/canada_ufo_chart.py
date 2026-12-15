"""Canadian UFO Survey: reports by year, 1989-2025, as an SVG for Wikimedia Commons and /press/.

Data: data/ufo_cases_canada.json (date and eval fields; eval == 'u' is unexplained).
Plain SVG, system fonts, no scripts. Run: python3 design/commons/canada_ufo_chart.py
Writes the SVG here and copies it to site/static/img/charts/.
"""
import collections
import json
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
NAME = 'Canadian_UFO_Survey_reports_by_year_1989-2025.svg'
MUTED, RED, INK, GRID = '#9DB7C9', '#C0392B', '#222222', '#DDDDDD'

records = json.load(open(os.path.join(ROOT, 'data', 'ufo_cases_canada.json'), encoding='utf-8'))
tot_by_yr = collections.Counter()
un_by_yr = collections.Counter()
for r in records:
    yr = int(str(r['date'])[:4])
    tot_by_yr[yr] += 1
    if r.get('eval') == 'u':
        un_by_yr[yr] += 1

years = sorted(tot_by_yr.keys())
total_reports = sum(tot_by_yr.values())
total_un = sum(un_by_yr.values())
un_pct = total_un / total_reports * 100.0
peak_yr = max(years, key=lambda yr: tot_by_yr[yr])
low_yr = min(years, key=lambda yr: tot_by_yr[yr])

assert total_reports == 17170, f'expected 17170, got {total_reports}'
assert len(years) == 37 and years[0] == 1989 and years[-1] == 2025
assert total_un == 1699 and round(un_pct, 1) == 9.9
assert peak_yr == 2012 and tot_by_yr[2012] == 1402
assert low_yr == 1989 and tot_by_yr[1989] == 150

W, H = 1080, 600
L, R, T, B = 80, 30, 96, 78
pw, ph = W - L - R, H - T - B
YMAX = 1600
slot = pw / len(years)
bw = slot * 0.72


def y(v):
    return T + ph - v / YMAX * ph


out = [
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="DejaVu Sans, Arial, sans-serif">',
    '<title>Canadian UFO Survey: reports by year, 1989 to 2025</title>',
    f'<rect width="{W}" height="{H}" fill="#FFFFFF"/>',
    f'<text x="{L}" y="38" font-size="22" font-weight="bold" fill="{INK}">Canadian UFO Survey: reports by year, 1989-2025</text>',
    f'<text x="{L}" y="64" font-size="14" fill="#555555">{total_reports:,} reports over {len(years)} years; {total_un:,} classified as unexplained ({un_pct:.1f}%). Peak: {tot_by_yr[peak_yr]:,} in {peak_yr}; lowest: {tot_by_yr[low_yr]:,} in {low_yr}.</text>',
]

for v in range(0, YMAX + 1, 200):
    out.append(f'<line x1="{L}" x2="{W - R}" y1="{y(v):.1f}" y2="{y(v):.1f}" stroke="{GRID}" stroke-width="1"/>')
    out.append(f'<text x="{L - 10}" y="{y(v) + 5:.1f}" font-size="13" text-anchor="end" fill="#555555">{v:,}</text>')

for i, yr in enumerate(years):
    tot = tot_by_yr[yr]
    un = un_by_yr[yr]
    x = L + i * slot + (slot - bw) / 2
    out.append(f'<rect x="{x:.1f}" y="{y(tot):.1f}" width="{bw:.1f}" height="{y(0) - y(tot):.1f}" fill="{MUTED}"><title>{yr}: {tot:,} reports, {un} unexplained</title></rect>')
    if un:
        out.append(f'<rect x="{x:.1f}" y="{y(un):.1f}" width="{bw:.1f}" height="{y(0) - y(un):.1f}" fill="{RED}"/>')
    if yr in (1989, 2012, 2025):
        out.append(f'<text x="{x + bw / 2:.1f}" y="{y(tot) - 6:.1f}" font-size="11.5" font-weight="bold" text-anchor="middle" fill="{INK}">{tot:,}</text>')
    out.append(
        f'<text x="{x + bw / 2:.1f}" y="{y(0) + 18:.1f}" font-size="11" text-anchor="middle" fill="{INK}" '
        f'transform="rotate(-45 {x + bw / 2:.1f} {y(0) + 18:.1f})" dx="-7">{yr}</text>'
    )

out.append(f'<line x1="{L}" x2="{W - R}" y1="{y(0):.1f}" y2="{y(0):.1f}" stroke="{INK}" stroke-width="1.5"/>')

# Legend in upper-left open area
lx, ly = L + 18, T + 8
out += [
    f'<rect x="{lx}" y="{ly}" width="16" height="16" fill="{MUTED}"/>',
    f'<text x="{lx + 24}" y="{ly + 13}" font-size="13.5" fill="{INK}">Other evaluations (explained, probable, insufficient info)</text>',
    f'<rect x="{lx}" y="{ly + 25}" width="16" height="16" fill="{RED}"/>',
    f'<text x="{lx + 24}" y="{ly + 38}" font-size="13.5" fill="{INK}">Unexplained ({total_un:,} total, {un_pct:.1f}%)</text>',
    f'<text x="{L}" y="{H - 12}" font-size="11.5" fill="#666666">Source: Canadian UFO Survey (Ufology Research), indexed at encounteratlas.com/ufo/canada/ (Encounter Atlas, CC BY-SA 4.0).</text>',
    '</svg>',
]

dest = os.path.join(HERE, NAME)
with open(dest, 'w', encoding='utf-8') as f:
    f.write('\n'.join(out) + '\n')
shutil.copy(dest, os.path.join(ROOT, 'site', 'static', 'img', 'charts', NAME))
print(f'{NAME}: total={total_reports}, years={len(years)} ({years[0]}-{years[-1]}), unexplained={total_un} ({un_pct:.1f}%), peak={peak_yr} ({tot_by_yr[peak_yr]}), lowest={low_yr} ({tot_by_yr[low_yr]})')
