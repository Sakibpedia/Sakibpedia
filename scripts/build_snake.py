"""Build light/dark animated contribution-snake SVGs from GitHub's public contribution calendar.

Used by .github/workflows/snake.yml and runnable locally with:
    python scripts/build_snake.py
"""

import re
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOCAL = ROOT / 'contrib.html'
URL = 'https://github.com/users/Sakibpedia/contributions'


def contribution_html():
    if LOCAL.exists():
        return LOCAL.read_text(encoding='utf-8', errors='ignore')
    request = urllib.request.Request(URL, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(request, timeout=30) as response:
        return response.read().decode('utf-8', errors='ignore')


cells = re.findall(r'data-date="(\d{4}-\d{2}-\d{2})"[^>]*data-level="(\d)"', contribution_html())
if len(cells) < 300:
    raise SystemExit(f'Expected 365 contribution days, parsed {len(cells)}')

WEEKS, CELL, STEP, OX, OY = 53, 10, 15, 10, 10
W = OX * 2 + WEEKS * STEP
H = OY * 2 + 7 * STEP


def xy(i):
    return OX + (i // 7) * STEP, OY + (i % 7) * STEP


PALETTES = {
    'light': ['#ebedf0', '#9be9a8', '#40c463', '#30a14e', '#216e39'],
    'dark': ['#161b22', '#0e4429', '#006d32', '#26a641', '#39d353'],
}
BODY = {
    'light': ['#e36a2c', '#bf8700', '#2da44e', '#1a7f37', '#116329'],
    'dark': ['#f0883e', '#d29922', '#3fb950', '#2ea043', '#238636'],
}


def make_svg(theme):
    colors = PALETTES[theme]
    bg = '#ffffff' if theme == 'light' else '#0d1117'
    ink = '#1f2328' if theme == 'light' else '#e6edf3'
    muted = '#59636e' if theme == 'light' else '#9198a1'

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H + 34}" '
        f'width="{W}" height="{H + 34}" role="img" '
        f'aria-label="Animated GitHub contribution graph with a snake crawling through active days">',
        f'<rect width="100%" height="100%" rx="12" fill="{bg}"/>',
        f'<text x="{OX}" y="{H + 24}" font-family="system-ui,sans-serif" font-size="12" '
        f'font-weight="600" fill="{ink}">365 days of contributions</text>',
        f'<text x="{W - OX}" y="{H + 24}" text-anchor="end" font-family="system-ui,sans-serif" '
        f'font-size="11" fill="{muted}">snake follows active days · auto-updated</text>',
    ]

    for i, (date, level) in enumerate(cells):
        x, y = xy(i)
        parts.append(
            f'<rect x="{x}" y="{y}" width="{CELL}" height="{CELL}" rx="2.5" '
            f'fill="{colors[int(level)]}"><title>{date} · level {level}</title></rect>'
        )

    active = [i for i, (_, level) in enumerate(cells) if int(level) > 0][:180]
    if len(active) > 1:
        d = 'M ' + ' L '.join(
            f'{xy(i)[0] + CELL / 2:.1f} {xy(i)[1] + CELL / 2:.1f}' for i in active
        )
        parts.append(f'<path d="{d}" fill="none" stroke="{muted}" stroke-width="2" opacity="0.25"/>')
        dur = 40
        for n in range(5, 0, -1):
            parts.append(
                f'<circle r="{6 - n * 0.6:.1f}" fill="{BODY[theme][n - 1]}">'
                f'<animateMotion dur="{dur}s" begin="-{n * 0.18:.2f}s" repeatCount="indefinite" path="{d}"/>'
                f'</circle>'
            )
        head = '#f85149' if theme == 'dark' else '#d1242f'
        parts.append(
            f'<circle r="7" fill="{head}" stroke="{bg}" stroke-width="1.5">'
            f'<animateMotion dur="{dur}s" repeatCount="indefinite" path="{d}"/>'
            f'</circle>'
        )

    parts.append('</svg>')
    return '\n'.join(parts)


for theme in ('dark', 'light'):
    path = ROOT / 'assets' / f'snake-{theme}.svg'
    path.write_text(make_svg(theme), encoding='utf-8')
    print(f'{path.name}: {len(cells)} days, {path.stat().st_size} bytes')
