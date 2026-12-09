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
    """Mothman wings & glowing eyes field-guide shield crest (Mike's pick, 2026-12-09, concept J)."""
    k = (200 - 2 * pad) / 200
    s = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">'
    if bg:
        s += f'<rect width="200" height="200" rx="40" fill="{bg}"/>'
    s += f'<g transform="translate({pad} {pad}) scale({k})">'
    # Outer cream silhouette (shield + sweeping wing shoulders)
    shield_outer = 'M100 10 C122 25 148 33 172 34 L172 52 C188 47 196 54 192 67 C187 82 178 93 169 101 C166 138 143 172 100 192 C57 172 34 138 31 101 C22 93 13 82 8 67 C4 54 12 47 28 52 L28 34 C52 33 78 25 100 10 Z'
    shield_dark = 'M100 20 C120 33 143 40 163 41 L163 102 C160 135 139 164 100 182 C61 164 40 135 37 102 L37 41 C57 40 80 33 100 20 Z'
    shield_fill = 'M100 26 C118 38 139 45 157 46 L157 101 C154 131 135 157 100 175 C65 157 46 131 43 101 L43 46 C61 45 82 38 100 26 Z'
    s += f'<path d="{shield_outer}" fill="#F3F1DA"/>'
    s += f'<path d="{shield_dark}" fill="#11221B"/>'
    s += f'<path d="{shield_fill}" fill="#234134"/>'
    # Golden 4-point north star above Mothman's head
    s += '<path d="M100 32 L104 46 L118 50 L104 54 L100 68 L96 54 L82 50 L96 46 Z" fill="#F2B33D"/>'
    # Mothman dark silhouette (wings, antennae, body, legs)
    moth = (
        # Upper wings
        'M100 84 C122 65 156 50 184 57 C190 59 187 69 180 79 C168 95 150 108 128 112 '
        # Right lower wing
        'C146 116 154 129 144 140 C134 149 118 144 111 131 '
        # Right leg & torso bottom
        'C113 144 111 157 105 165 C103 158 102 151 100 148 '
        'C98 151 97 158 95 165 C89 157 87 144 89 131 '
        # Left lower wing
        'C82 144 66 149 56 140 C46 129 54 116 72 112 '
        # Left upper wing
        'C50 108 32 95 20 79 C13 69 10 59 16 57 C44 50 78 65 100 84 Z'
    )
    head_ant = (
        'M84 82 C83 70 90 64 100 64 C110 64 117 70 116 82 '
        'C116 92 109 99 100 99 C91 99 84 92 84 82 Z'
    )
    s += f'<path d="{moth}" fill="#0E1C16"/>'
    s += f'<path d="{head_ant}" fill="#0E1C16"/>'
    # Swept antennae
    s += '<path d="M93 67 C89 58 84 53 78 51 M107 67 C111 58 116 53 122 51" fill="none" stroke="#0E1C16" stroke-width="4.5" stroke-linecap="round"/>'
    # Burnt-amber upper & lower wing markings
    if not bold:
        s += '<path d="M123 82 C142 70 163 63 176 66 C168 82 152 94 132 98 C144 90 155 81 163 73 C149 74 136 80 123 82 Z" fill="#D96B2B"/>'
        s += '<path d="M77 82 C58 70 37 63 24 66 C32 82 48 94 68 98 C56 90 45 81 37 73 C51 74 64 80 77 82 Z" fill="#D96B2B"/>'
        s += '<path d="M119 119 C131 120 139 127 135 135 C129 139 121 135 117 127 C124 130 129 131 131 128 C131 125 126 122 119 119 Z" fill="#D96B2B"/>'
        s += '<path d="M81 119 C69 120 61 127 65 135 C71 139 79 135 83 127 C76 130 71 131 69 128 C69 125 74 122 81 119 Z" fill="#D96B2B"/>'
    else:
        s += '<path d="M122 84 C143 70 164 62 178 66 C169 84 152 96 129 100 Z" fill="#D96B2B"/>'
        s += '<path d="M78 84 C57 70 36 62 22 66 C31 84 48 96 71 100 Z" fill="#D96B2B"/>'
    # Glowing red-orange Mothman eyes
    er = '6.2' if bold else '5.2'
    s += f'<ellipse cx="92" cy="83" rx="{er}" ry="3.8" transform="rotate(14 92 83)" fill="#E04728"/>'
    s += f'<ellipse cx="108" cy="83" rx="{er}" ry="3.8" transform="rotate(-14 108 83)" fill="#E04728"/>'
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
