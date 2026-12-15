"""US congressional public UFO hearings, 1966-2025: a timeline SVG for Wikimedia Commons and /press/.

Data: data/on_the_record.json (US hearings only). Plain SVG, system fonts, no scripts.
Run: python3 design/commons/us_hearings_chart.py
Writes the SVG here and copies it to site/static/img/charts/.
"""
import datetime
import json
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
NAME = 'US_congressional_UFO_hearings_1966-2025.svg'
MUTED, RED, INK, GRID = '#9DB7C9', '#C0392B', '#222222', '#DDDDDD'

data = json.load(open(os.path.join(ROOT, 'data', 'on_the_record.json'), encoding='utf-8'))
hearings = sorted([h for h in data['hearings'] if h.get('country') == 'us'], key=lambda h: h['date'])

for h in hearings:
    body = h.get('body', '')
    h['_chamber'] = 'Senate' if body.startswith('Senate') else 'House'
    dt = datetime.date.fromisoformat(h['date'])
    h['_year'] = dt.year
    h['_dec'] = dt.year + (dt.timetuple().tm_yday - 1) / 365.25
    h['_mon_yr'] = dt.strftime('%b %Y')

n_house = sum(1 for h in hearings if h['_chamber'] == 'House')
n_senate = sum(1 for h in hearings if h['_chamber'] == 'Senate')
gap_years = hearings[2]['_year'] - hearings[1]['_year']

assert len(hearings) == 8, f'expected 8 US hearings, got {len(hearings)}'
assert n_house == 6 and n_senate == 2
assert gap_years == 54 and hearings[1]['_year'] == 1968 and hearings[2]['_year'] == 2022

SHORT_LABELS = {
    '1966-04-05': 'Armed Services',
    '1968-07-29': 'Science & Astronautics',
    '2022-05-17': 'Intelligence Subcomm.',
    '2023-04-19': 'Armed Services (AARO)',
    '2023-07-26': 'Oversight (Grusch et al.)',
    '2024-11-13': 'Oversight Subcomms.',
    '2024-11-19': 'Armed Services (Kosloski)',
    '2025-09-09': 'Oversight Task Force',
}

W, H = 1080, 520
L, R = 60, 60
Y0, Y1 = 1965.0, 2027.0
AY = 292
pw = W - L - R


def x(yr):
    return L + (yr - Y0) / (Y1 - Y0) * pw


out = [
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="DejaVu Sans, Arial, sans-serif">',
    '<title>US congressional public UFO hearings, 1966 to 2025</title>',
    f'<rect width="{W}" height="{H}" fill="#FFFFFF"/>',
    f'<text x="40" y="38" font-size="22" font-weight="bold" fill="{INK}">US congressional public UFO hearings, 1966-2025</text>',
    f'<text x="40" y="64" font-size="14" fill="#555555">{len(hearings)} public hearings ({n_house} House, {n_senate} Senate), separated by a {gap_years}-year gap from 1968 to 2022.</text>',
]

# Decade grid lines and labels
for yr in range(1970, 2030, 10):
    gx = x(yr)
    out.append(f'<line x1="{gx:.1f}" x2="{gx:.1f}" y1="100" y2="{H - 72}" stroke="{GRID}" stroke-width="1"/>')
    out.append(f'<text x="{gx:.1f}" y="{AY + 26}" font-size="12" text-anchor="middle" fill="#666666">{yr}</text>')

# Highlight the 54-year gap (1968 to 2022)
x_gap1 = x(hearings[1]['_dec'])
x_gap2 = x(hearings[2]['_dec'])
out.append(f'<rect x="{x_gap1:.1f}" y="{AY - 10}" width="{x_gap2 - x_gap1:.1f}" height="20" fill="#F5F7F9" stroke="{GRID}" stroke-dasharray="4 3"/>')
out.append(f'<text x="{(x_gap1 + x_gap2) / 2:.1f}" y="{AY - 22}" font-size="13.5" font-weight="bold" text-anchor="middle" fill="#555555">54-year gap (1968 to 2022)</text>')

# Main horizontal timeline axis
out.append(f'<line x1="{L}" x2="{W - R}" y1="{AY}" y2="{AY}" stroke="{INK}" stroke-width="2"/>')

# Non-overlapping callout coordinates (lx, ly, anchor) for each of the 8 hearings
LAYOUT = [
    (60, 152, 'start'),    # 1966 House (above left)
    (112, 392, 'start'),   # 1968 House (below left)
    (660, 118, 'end'),     # 2022 House (above, tier 1)
    (730, 174, 'end'),     # 2023 Apr Senate (above, tier 2)
    (800, 230, 'end'),     # 2023 Jul House (above, tier 3)
    (820, 356, 'end'),     # 2024 Nov 13 House (below, tier 1)
    (870, 404, 'end'),     # 2024 Nov 19 Senate (below, tier 2)
    (1020, 448, 'end'),    # 2025 Sep House (below, tier 3)
]

for h, (lx, ly, anchor) in zip(hearings, LAYOUT):
    px = x(h['_dec'])
    is_senate = h['_chamber'] == 'Senate'
    col = RED if is_senate else MUTED
    stroke_col = RED if is_senate else '#5A7D95'
    # Leader line from dot to label
    elbow_y = ly + 4 if ly < AY else ly - 4
    line_end_x = lx + 6 if anchor == 'end' else lx - 6
    if anchor == 'start':
        out.append(f'<polyline points="{px:.1f},{AY} {px:.1f},{elbow_y:.1f} {lx:.1f},{elbow_y:.1f}" fill="none" stroke="{stroke_col}" stroke-width="1.2"/>')
    else:
        out.append(f'<polyline points="{px:.1f},{AY} {px:.1f},{elbow_y:.1f} {line_end_x:.1f},{elbow_y:.1f}" fill="none" stroke="{stroke_col}" stroke-width="1.2"/>')
    title_line = f'{h["_year"]} {h["_chamber"]}'
    sub_line = f'{h["_mon_yr"]} - {SHORT_LABELS[h["date"]]}'
    out.append(f'<text x="{lx}" y="{ly}" font-size="12.5" font-weight="bold" text-anchor="{anchor}" fill="{RED if is_senate else INK}">{title_line}</text>')
    out.append(f'<text x="{lx}" y="{ly + 15}" font-size="11" text-anchor="{anchor}" fill="#555555">{sub_line.replace("&", "&amp;")}</text>')

# Draw dots on top of axis and lines
for h in hearings:
    px = x(h['_dec'])
    is_senate = h['_chamber'] == 'Senate'
    col = RED if is_senate else MUTED
    out.append(f'<circle cx="{px:.1f}" cy="{AY}" r="6.5" fill="{col}" stroke="{INK}" stroke-width="1.4"><title>{h["date"]} ({h["_chamber"]}): {h["title"].replace("&", "&amp;")}</title></circle>')

# Legend
out += [
    f'<circle cx="48" cy="{H - 42}" r="6" fill="{MUTED}" stroke="{INK}" stroke-width="1.4"/>',
    f'<text x="62" y="{H - 38}" font-size="13" fill="{INK}">House ({n_house})</text>',
    f'<circle cx="155" cy="{H - 42}" r="6" fill="{RED}" stroke="{INK}" stroke-width="1.4"/>',
    f'<text x="169" y="{H - 38}" font-size="13" fill="{INK}">Senate ({n_senate})</text>',
    f'<text x="40" y="{H - 12}" font-size="11.5" fill="#666666">Source: Official US congressional hearing records, catalogued at encounteratlas.com/ufo/hearings/ (Encounter Atlas, CC BY-SA 4.0).</text>',
    '</svg>',
]

dest = os.path.join(HERE, NAME)
with open(dest, 'w', encoding='utf-8') as f:
    f.write('\n'.join(out) + '\n')
shutil.copy(dest, os.path.join(ROOT, 'site', 'static', 'img', 'charts', NAME))
print(f'{NAME}: total={len(hearings)}, House={n_house}, Senate={n_senate}, gap={gap_years}y ({hearings[1]["_year"]}-{hearings[2]["_year"]})')
