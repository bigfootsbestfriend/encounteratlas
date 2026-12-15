"""Project Blue Book case files by month (US National Archives), as an SVG for Wikimedia Commons and /press/.

Data: data/bluebook.json (month field). Plain SVG, system fonts, no scripts.
Run: python3 design/commons/blue_book_months_chart.py
Writes the SVG here and copies it to site/static/img/charts/.
"""
import collections
import json
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
NAME = 'Project_Blue_Book_case_files_by_month.svg'
MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
MUTED, RED, INK, GRID = '#9DB7C9', '#C0392B', '#222222', '#DDDDDD'

records = json.load(open(os.path.join(ROOT, 'data', 'bluebook.json'), encoding='utf-8'))
counts = collections.Counter(r['month'] for r in records if r.get('month'))
vals = [counts.get(m, 0) for m in range(1, 13)]
total_files = len(records)
dated_files = sum(vals)
peak_idx = vals.index(max(vals))
low_idx = vals.index(min(vals))

assert total_files == 10622, f'expected 10622 files, got {total_files}'
assert dated_files == 10158, f'expected 10158 dated files, got {dated_files}'
assert vals[7] == 1178 and vals[6] == 1143 and vals[11] == 617

W, H = 1000, 560
L, R, T, B = 80, 30, 96, 72
pw, ph = W - L - R, H - T - B
YMAX = 1400
slot = pw / 12
bw = slot * 0.68


def y(v):
    return T + ph - v / YMAX * ph


out = [
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="DejaVu Sans, Arial, sans-serif">',
    '<title>Project Blue Book case files by month</title>',
    f'<rect width="{W}" height="{H}" fill="#FFFFFF"/>',
    f'<text x="{L}" y="38" font-size="22" font-weight="bold" fill="{INK}">Project Blue Book case files by month</text>',
    f'<text x="{L}" y="64" font-size="14" fill="#555555">{dated_files:,} files with a recorded month (of {total_files:,} mapped). Peak: Aug ({vals[7]:,}) and Jul ({vals[6]:,}); lowest: Dec ({vals[11]:,}).</text>',
]

for v in range(0, YMAX + 1, 200):
    out.append(f'<line x1="{L}" x2="{W - R}" y1="{y(v):.1f}" y2="{y(v):.1f}" stroke="{GRID}" stroke-width="1"/>')
    out.append(f'<text x="{L - 10}" y="{y(v) + 5:.1f}" font-size="13" text-anchor="end" fill="#555555">{v:,}</text>')

for i, (mon, val) in enumerate(zip(MONTHS, vals)):
    x = L + i * slot + (slot - bw) / 2
    col = RED if i == peak_idx else MUTED
    out.append(f'<rect x="{x:.1f}" y="{y(val):.1f}" width="{bw:.1f}" height="{y(0) - y(val):.1f}" fill="{col}"><title>{mon}: {val:,} case files</title></rect>')
    out.append(f'<text x="{x + bw / 2:.1f}" y="{y(val) - 7:.1f}" font-size="12" text-anchor="middle" fill="{INK if i == peak_idx else "#444444"}"{" font-weight=\"bold\"" if i == peak_idx else ""}>{val:,}</text>')
    out.append(f'<text x="{x + bw / 2:.1f}" y="{y(0) + 22:.1f}" font-size="13" text-anchor="middle" fill="{INK}">{mon}</text>')

out.append(f'<line x1="{L}" x2="{W - R}" y1="{y(0):.1f}" y2="{y(0):.1f}" stroke="{INK}" stroke-width="1.5"/>')
out.append(f'<text x="{L}" y="{H - 12}" font-size="11.5" fill="#666666">Source: US National Archives Project Blue Book microfilm, indexed at encounteratlas.com/ufo/blue-book/ (Encounter Atlas, CC BY-SA 4.0).</text>')
out.append('</svg>')

dest = os.path.join(HERE, NAME)
with open(dest, 'w', encoding='utf-8') as f:
    f.write('\n'.join(out) + '\n')
shutil.copy(dest, os.path.join(ROOT, 'site', 'static', 'img', 'charts', NAME))
print(f'{NAME}: total={total_files}, dated={dated_files}, peak={MONTHS[peak_idx]} {vals[peak_idx]}, Jul={vals[6]}, lowest={MONTHS[low_idx]} {vals[low_idx]}')
