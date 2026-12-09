"""Build the Encounter Atlas logo files: a square folded field map with a dashed trail to a big footprint
(Mike's pick, 2026-10-12, from logo round 3; the earlier Dogman tile is kept as tile() for reference).

Writes site/static/logo-mark.svg (header/footer), favicon.svg (bolder, for 16-32px), app-icon.svg and the
app-192/app-512/apple-touch-icon PNGs. The Dogman silhouette is inlined so the SVGs work as <img> and favicons.
"""
import os, re, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = os.path.join(ROOT, 'site', 'static')
art = open(os.path.join(S, 'art', 'dogman.svg')).read()
paths = ''.join(re.findall(r'<path[^>]*/>', art, re.S)).replace('#14211B', '#0E1712')
SKY = ('#3B4C6B', '#1B2A3A')
MOON, CREAM, RIDGE, PINES = '#F3E3B8', '#F3E3B8', '#5E4A3A', '#1E3A2F'


def tile(frame=4, inset=6, rx=10, dog=(22, 26, 160), ridge=True, pines=True, moon=(150, 52, 24)):
    x, y, w = dog
    e = 200 - 2 * inset
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">'
            f'<defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{SKY[0]}"/><stop offset="1" stop-color="{SKY[1]}"/></linearGradient>'
            f'<clipPath id="c"><rect x="{inset}" y="{inset}" width="{e}" height="{e}" rx="{rx}"/></clipPath></defs>'
            f'<g clip-path="url(#c)"><rect width="200" height="200" fill="url(#s)"/><circle cx="{moon[0]}" cy="{moon[1]}" r="{moon[2]}" fill="{MOON}" opacity=".92"/>'
            + (f'<path d="M0 152L30 120 55 138 85 104 120 134 150 110 200 142V200H0Z" fill="{RIDGE}" opacity=".55"/>' if ridge else '')
            + (f'<path d="M0 182L14 146 28 182 40 138 54 182 146 182 160 132 174 182 188 142 200 182V200H0Z" fill="{PINES}"/>' if pines else
               f'<rect y="178" width="200" height="22" fill="{PINES}"/>')
            + f'<svg x="{x}" y="{y}" width="{w}" height="{w}" viewBox="0 0 800 800">{paths}</svg></g>'
            + (f'<rect x="{inset}" y="{inset}" width="{e}" height="{e}" rx="{rx}" fill="none" stroke="{CREAM}" stroke-width="{frame}"/>' if frame else '')
            + '</svg>')


def w(name, svg):
    open(os.path.join(S, name), 'w').write(svg)


FOOT = ('<path d="M30 26c-14 0-20 12-19 26 1 12 4 20 4 28 0 9 6 14 13 14s14-6 14-16c0-11 8-19 8-31 0-12-8-21-20-21Z"/>'
        '<circle cx="13" cy="18" r="6"/><circle cx="23" cy="11" r="6.2"/><circle cx="34" cy="9.5" r="6"/><circle cx="44" cy="13" r="5.4"/><circle cx="51" cy="21" r="4.6"/>')
ROUTE, X, CRE1, CRE2, LINE = '#13261F', '#B4471E', '#E9DFC4', '#D8CBA6', '#8C7B4E'


def fieldmap(bg=None, pad=0, bold=1.0, contours=True):
    """Square folded map: 4 creased panels, faint contours, a dashed trail from a red X to a footprint."""
    k = (200 - 2 * pad) / 200
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">'
    if bg:
        s += f'<rect width="200" height="200" rx="40" fill="{bg}"/>'
    s += f'<g transform="translate({pad} {pad}) scale({k})">'
    for i in range(4):
        x0, x1 = i * 50, (i + 1) * 50
        a, b = (10, 0) if i % 2 == 0 else (0, 10)
        s += f'<path d="M{x0} {a}L{x1} {b}V{190 + b}L{x0} {190 + a}Z" fill="{CRE2 if i % 2 else CRE1}"/>'
    if contours:
        s += (f'<g fill="none" stroke="{LINE}" stroke-width="3" opacity=".4"><path d="M8 62q50-22 100 4t86-8"/>'
              f'<path d="M8 128q60 26 120-4t66 12"/></g>')
    s += (f'<path d="M30 168C56 136 66 176 92 146S112 92 124 100" fill="none" stroke="{ROUTE}" stroke-width="{7 * bold}" '
          f'stroke-dasharray="{9 * bold} {8 * bold}" stroke-linecap="round"/>'
          f'<g transform="rotate(14 150 74) translate(116 18) scale(1.12)" fill="{ROUTE}">{FOOT}</g>'
          f'<path d="M18 178l18-18M18 160l18 18" stroke="{X}" stroke-width="{8 * bold}" stroke-linecap="round"/></g></svg>')
    return s


def mothman_crest(bg=None, pad=0, bold=False):
    """High-contrast Mothman wings & glowing eyes shield crest (readable at 32-42px navbar and 16px favicon)."""
    k = (200 - 2 * pad) / 200
    s = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">'
    if bg:
        s += f'<rect width="200" height="200" rx="40" fill="{bg}"/>'
    s += f'<g transform="translate({pad} {pad}) scale({k})">'
    # Outer cream shield + sweeping wing shoulders (high contrast against dark #13261F header)
    shield_outer = 'M100 8 C124 23 150 31 174 32 L174 49 C190 45 198 53 194 68 C189 84 180 96 170 104 C167 141 144 175 100 194 C56 175 33 141 30 104 C20 96 11 84 6 68 C2 53 10 45 26 49 L26 32 C50 31 76 23 100 8 Z'
    shield_dark = 'M100 18 C121 31 144 38 164 39 L164 103 C161 136 140 165 100 184 C60 165 39 136 36 103 L36 39 C56 38 79 31 100 18 Z'
    # Bright lantern-gold inner sky/moon backdrop so Mothman's dark silhouette pops at 36px!
    shield_fill = 'M100 25 C119 37 140 44 157 45 L157 102 C154 132 135 158 100 176 C65 158 46 132 43 102 L43 45 C60 44 81 37 100 25 Z'
    s += f'<path d="{shield_outer}" fill="#F3F1DA"/>'
    s += f'<path d="{shield_dark}" fill="#11221B"/>'
    s += f'<path d="{shield_fill}" fill="#F2B33D"/>'
    # Warm cream full moon halo behind Mothman's head/upper chest for extra crisp separation
    s += '<circle cx="100" cy="88" r="46" fill="#F8E7B5" opacity=".7"/>'
    # Crisp dark-spruce star above Mothman's head
    s += '<path d="M100 31 L104 43 L116 47 L104 51 L100 63 L96 51 L84 47 L96 43 Z" fill="#11221B"/>'
    # Bold Mothman dark silhouette (wider, cleaner shape for small-size legibility)
    moth = (
        'M100 84 C122 62 156 47 186 55 C192 57 190 69 182 81 C169 98 150 111 127 115 '
        'C146 120 154 134 143 146 C133 155 117 149 110 135 '
        'C112 148 110 161 104 170 C102 162 101 155 100 151 '
        'C99 155 98 162 96 170 C90 161 88 148 90 135 '
        'C83 149 67 155 57 146 C46 134 54 120 73 115 '
        'C50 111 31 98 18 81 C10 69 8 57 14 55 C44 47 78 62 100 84 Z'
    )
    head_ant = (
        'M82 82 C81 69 89 62 100 62 C111 62 119 69 118 82 '
        'C118 94 110 101 100 101 C90 101 82 94 82 82 Z'
    )
    s += f'<path d="{moth}" fill="#0E1C16"/>'
    s += f'<path d="{head_ant}" fill="#0E1C16"/>'
    # Bold swept antennae
    s += '<path d="M92 66 C87 56 81 51 74 49 M108 66 C113 56 119 51 126 49" fill="none" stroke="#0E1C16" stroke-width="5.5" stroke-linecap="round"/>'
    # Burnt-amber wing accents (clean bold crescents)
    if not bold:
        s += '<path d="M124 83 C144 69 165 62 178 65 C169 82 152 94 132 98 C144 90 156 81 164 73 C149 74 137 80 124 83 Z" fill="#D96B2B"/>'
        s += '<path d="M76 83 C56 69 35 62 22 65 C31 82 48 94 68 98 C56 90 44 81 36 73 C51 74 63 80 76 83 Z" fill="#D96B2B"/>'
    # Big, unmistakable glowing red-orange Mothman eyes
    er = '7.4' if bold else '6.6'
    ery = '5.2' if bold else '4.6'
    s += f'<ellipse cx="90.5" cy="83" rx="{er}" ry="{ery}" transform="rotate(14 90.5 83)" fill="#FF4422"/>'
    s += f'<ellipse cx="109.5" cy="83" rx="{er}" ry="{ery}" transform="rotate(-14 109.5 83)" fill="#FF4422"/>'
    # Tiny bright specular glint in each eye so they really glow
    s += '<circle cx="89" cy="81.5" r="1.6" fill="#FFE8B5"/>'
    s += '<circle cx="108" cy="81.5" r="1.6" fill="#FFE8B5"/>'
    s += '</g></svg>'
    return s


w('logo-mark.svg', mothman_crest())
# Favicon: bolder wing accents and larger glowing eyes so it reads at 16-32px
w('favicon.svg', mothman_crest(bg='#13261F', pad=10, bold=True))
# App icon: full bleed (platforms add their own rounding)
w('app-icon.svg', mothman_crest(bg='#13261F', pad=18).replace('rx="40"', 'rx="0"'))
for px, name in ((192, 'app-192.png'), (512, 'app-512.png'), (180, 'apple-touch-icon.png')):
    subprocess.run(['rsvg-convert', '-w', str(px), '-h', str(px), '-o', os.path.join(S, name), os.path.join(S, 'app-icon.svg')], check=True)
print('logo files written')
