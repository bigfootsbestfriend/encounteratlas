"""Project Blue Book case files by US state (US National Archives), as an SVG for Wikimedia Commons and /press/.

Data: data/bluebook.json (US records, a1 state code). Plain SVG, system fonts, no scripts.
Run: python3 design/commons/blue_book_states_chart.py
Writes the SVG here and copies it to site/static/img/charts/.
"""
import collections
import json
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
NAME = 'Project_Blue_Book_case_files_by_US_state.svg'
MUTED, RED, INK, GRID = '#9DB7C9', '#C0392B', '#222222', '#DDDDDD'

STATES = {
    'AL': 'Alabama', 'AK': 'Alaska', 'AZ': 'Arizona', 'AR': 'Arkansas', 'CA': 'California',
    'CO': 'Colorado', 'CT': 'Connecticut', 'DE': 'Delaware', 'DC': 'District of Columbia', 'FL': 'Florida',
    'GA': 'Georgia', 'HI': 'Hawaii', 'ID': 'Idaho', 'IL': 'Illinois', 'IN': 'Indiana',
    'IA': 'Iowa', 'KS': 'Kansas', 'KY': 'Kentucky', 'LA': 'Louisiana', 'ME': 'Maine',
    'MD': 'Maryland', 'MA': 'Massachusetts', 'MI': 'Michigan', 'MN': 'Minnesota', 'MS': 'Mississippi',
    'MO': 'Missouri', 'MT': 'Montana', 'NE': 'Nebraska', 'NV': 'Nevada', 'NH': 'New Hampshire',
    'NJ': 'New Jersey', 'NM': 'New Mexico', 'NY': 'New York', 'NC': 'North Carolina', 'ND': 'North Dakota',
    'OH': 'Ohio', 'OK': 'Oklahoma', 'OR': 'Oregon', 'PA': 'Pennsylvania', 'RI': 'Rhode Island',
    'SC': 'South Carolina', 'SD': 'South Dakota', 'TN': 'Tennessee', 'TX': 'Texas', 'UT': 'Utah',
    'VT': 'Vermont', 'VA': 'Virginia', 'WA': 'Washington', 'WV': 'West Virginia', 'WI': 'Wisconsin',
    'WY': 'Wyoming',
}

records = json.load(open(os.path.join(ROOT, 'data', 'bluebook.json'), encoding='utf-8'))
us_records = [r for r in records if r.get('cc') == 'US' and r.get('a1')]
counts = collections.Counter(r['a1'] for r in us_records)
rows = sorted(((code, STATES[code], n) for code, n in counts.items()), key=lambda t: (-t[2], t[1]))

total_mapped = sum(n for _, _, n in rows)
assert total_mapped == 8599, f'expected 8599, got {total_mapped}'
assert len(rows) == 51, f'expected 51 jurisdictions, got {len(rows)}'
assert counts['OH'] == 1060 and counts['CA'] == 794 and counts['NY'] == 595 and counts['RI'] == 5

W = 1000
L, R, T, B = 175, 65, 108, 48
RH = 22
BH = 15
H = T + len(rows) * RH + B
pw = W - L - R
XMAX = 1200


def x(v):
    return L + v / XMAX * pw


out = [
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="DejaVu Sans, Arial, sans-serif">',
    '<title>Project Blue Book case files by US state</title>',
    f'<rect width="{W}" height="{H}" fill="#FFFFFF"/>',
    f'<text x="24" y="38" font-size="22" font-weight="bold" fill="{INK}">Project Blue Book case files by US state</text>',
    f'<text x="24" y="64" font-size="14" fill="#555555">{total_mapped:,} mapped US case files across {len(rows)} jurisdictions (50 states and DC). Led by Ohio ({counts["OH"]:,}), California ({counts["CA"]:,}) and New York ({counts["NY"]:,}).</text>',
]

for v in range(0, XMAX + 1, 200):
    out.append(f'<line x1="{x(v):.1f}" x2="{x(v):.1f}" y1="{T - 6}" y2="{H - B}" stroke="{GRID}" stroke-width="1"/>')
    out.append(f'<text x="{x(v):.1f}" y="{T - 13}" font-size="12" text-anchor="middle" fill="#555555">{v:,}</text>')

for i, (code, name, val) in enumerate(rows):
    y = T + i * RH
    col = RED if i == 0 else MUTED
    bw = max(x(val) - L, 2.5)
    out.append(f'<text x="{L - 10}" y="{y + 13}" font-size="12" text-anchor="end" fill="{INK}">{name}</text>')
    out.append(f'<rect x="{L:.1f}" y="{y + 2}" width="{bw:.1f}" height="{BH}" fill="{col}"><title>{name}: {val:,} case files</title></rect>')
    out.append(f'<text x="{L + bw + 6:.1f}" y="{y + 13}" font-size="11.5" fill="{INK if i == 0 else "#444444"}"{" font-weight=\"bold\"" if i == 0 else ""}>{val:,}</text>')

out.append(f'<line x1="{L}" x2="{L}" y1="{T - 6}" y2="{H - B}" stroke="{INK}" stroke-width="1.5"/>')
out.append(f'<text x="24" y="{H - 14}" font-size="11.5" fill="#666666">Source: US National Archives Project Blue Book microfilm, mapped at encounteratlas.com/ufo/blue-book/ (Encounter Atlas, CC BY-SA 4.0).</text>')
out.append('</svg>')

dest = os.path.join(HERE, NAME)
with open(dest, 'w', encoding='utf-8') as f:
    f.write('\n'.join(out) + '\n')
shutil.copy(dest, os.path.join(ROOT, 'site', 'static', 'img', 'charts', NAME))
print(f'{NAME}: mapped={total_mapped}, jurisdictions={len(rows)}, OH={counts["OH"]}, CA={counts["CA"]}, NY={counts["NY"]}, RI={counts["RI"]}')
