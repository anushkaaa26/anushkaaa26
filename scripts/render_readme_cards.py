"""Render the profile's self-contained pastel pink & warm cocoa SVG cards. Run with --refresh for public GitHub data."""
from __future__ import annotations

import argparse
import base64
import calendar
import datetime as dt
import html
import json
import os
import re
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
DIR = ROOT / 'cards'
DATA = ROOT / 'data'

CREAM = '#fff7f9'
BLUSH = '#ffe8f0'
LATTE = '#f8eae0'
ROSE_CARD = '#fdeaf0'
BORDER = '#f2cbd8'
LATTE_BORDER = '#e8cbb8'
COCOA = '#3d252b'
MUTED = '#87666e'
PINK = '#ec4899'
SOFT_PINK = '#f472b6'
BERRY = '#be4b78'
CARAMEL = '#b97353'
SAGE = '#4f8f70'

STATIC = os.environ.get('STATIC') == '1'
OUT = Path(os.environ['CARD_OUTPUT']) if os.environ.get('CARD_OUTPUT') else DIR
OUT.mkdir(parents=True, exist_ok=True)


def font(name: str) -> str:
    return base64.b64encode((DIR / name).read_bytes()).decode()


FONT = (
    f"@font-face{{font-family:Instrument;src:url(data:font/woff;base64,{font('serif.woff')})}}"
    f"@font-face{{font-family:Instrument;font-style:italic;src:url(data:font/woff;base64,{font('serif-italic.woff')})}}"
)

MOTION = """
.r{animation:rise .62s both var(--d,0s);transform-box:fill-box;transform-origin:center}
.a{animation:appear .28s both var(--d,0s)}
.b{animation:grow .75s cubic-bezier(.15,.74,.27,1) both var(--d,0s);transform-box:fill-box;transform-origin:bottom}
.t{animation:tile .79s cubic-bezier(.16,.94,.28,1.14) both var(--d,0s);transform-box:fill-box;transform-origin:bottom}
.glow{animation:shine 4.2s 1.2s infinite}
.twinkle{animation:twinkle 3s ease-in-out infinite var(--d,0s);transform-box:fill-box;transform-origin:center}
.flow{stroke-dasharray:5 5;animation:dashFlow 2s linear infinite}
.count-frame{opacity:0;animation:countFrame .065s steps(1,end) var(--d)}
.count-final{animation:appear .08s both var(--d)}
@keyframes countFrame{from{opacity:1}to{opacity:0}}
@keyframes rise{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:translateY(0)}}
@keyframes appear{from{opacity:0}to{opacity:1}}
@keyframes grow{from{transform:scaleY(.04)}to{transform:scaleY(1)}}
@keyframes tile{from{opacity:0;transform:translateY(23px) rotate(-2deg)}to{opacity:1;transform:none}}
@keyframes shine{0%,40%,100%{opacity:1}65%{opacity:.72}}
@keyframes twinkle{0%,100%{opacity:.95;transform:scale(1)}50%{opacity:.35;transform:scale(.75)}}
@keyframes dashFlow{to{stroke-dashoffset:-20}}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transform:none!important;opacity:1!important}.count-frame{display:none!important}}
"""


def esc(x: object) -> str:
    return html.escape(str(x), quote=True)


def tx(x: float, y: float, s: object, sz: int = 14, fill: str = COCOA, kind: str = 'sans', attr: str = '') -> str:
    ff = {
        'sans': 'system-ui, -apple-system, sans-serif',
        'mono': 'ui-monospace, SFMono-Regular, Menlo, monospace',
        'serif': 'Instrument, Georgia, serif',
    }[kind]
    return f'<text x="{x}" y="{y}" font-family="{ff}" font-size="{sz}" fill="{fill}" {attr}>{esc(s)}</text>'


def rect(x: float, y: float, w: float, h: float, fill: str, rx: int = 0, attr: str = '') -> str:
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" {attr}/>'


def card_frame(w: int, h: int, bg: str = CREAM, border: str = BORDER, accent: str | None = None, rx: int = 18) -> str:
    base = rect(0.5, 0.5, w - 1, h - 1, bg, rx, f'stroke="{border}" stroke-width="1.2"')
    if accent:
        base += rect(22, 0.5, w - 44, 3, accent, 2)
    return base


def sparkle(x: float, y: float, size: float, fill: str, delay: float = 0.0) -> str:
    s = size
    d = f'M{x} {y - s} Q{x} {y} {x + s} {y} Q{x} {y} {x} {y + s} Q{x} {y} {x - s} {y} Q{x} {y} {x} {y - s}Z'
    return f'<path d="{d}" fill="{fill}" class="twinkle" style="--d:{delay:.2f}s"/>'


def anim(cls: str, delay: float) -> str:
    return f'class="{cls}" style="--d:{delay:.2f}s"'


def svg(name: str, w: int, h: int, body: str, title: str, desc: str = '', use_font: bool = True) -> None:
    css = (FONT if use_font else '') + ('' if STATIC else MOTION)
    data = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img"><title>{esc(title)}</title>'
        f'<desc>{esc(desc)}</desc><style>{css}</style>{body}</svg>\n'
    )
    (OUT / (name + '.svg')).write_text(data, encoding='utf-8')


def refresh() -> None:
    now = dt.datetime.now(dt.timezone.utc).date()
    start = now.replace(month=1, day=1)
    url = f'https://github.com/users/anushkaaa26/contributions?from={start}&to={now}'
    with urlopen(Request(url, headers={'User-Agent': 'Anushka GitHub README card renderer'}), timeout=40) as res:
        s = res.read(2_000_000).decode()
    ids = dict(re.findall(r'data-date="([0-9-]+)" id="([^"]+)"', s))
    tips = dict(re.findall(r'<tool-tip\b[^>]*\bfor="([^"]+)"[^>]*>([^<]+)</tool-tip>', s))
    day = {}
    for n in range((now - start).days + 1):
        d = (start + dt.timedelta(days=n)).isoformat()
        m = re.match(r'(\d+|No) contributions?\b', html.unescape(tips.get(ids.get(d, ''), '')))
        if not m:
            raise ValueError('Missing public GitHub count for ' + d)
        day[d] = 0 if m[1] == 'No' else int(m[1])
    (DATA / 'contributions.json').write_text(json.dumps(day, indent=2) + '\n', encoding='utf-8')


parser = argparse.ArgumentParser()
parser.add_argument('--refresh', action='store_true')
parser.add_argument('--stats-only', action='store_true')
args = parser.parse_args()
if args.refresh:
    refresh()

d = json.loads((DATA / 'contributions.json').read_text(encoding='utf-8'))
days = sorted((dt.date.fromisoformat(k), v) for k, v in d.items())
first, last = days[0][0], days[-1][0]
assert first.month == 1 and first.day == 1 and first.year == last.year
assert [a for a, _ in days] == [first + dt.timedelta(days=i) for i in range((last - first).days + 1)]
assert all(type(n) is int and n >= 0 for _, n in days)
total = sum(n for _, n in days)
active = sum(n > 0 for _, n in days)
peak = max(n for _, n in days)
best = term = 0
for _, n in days:
    term = term + 1 if n else 0
    best = max(best, term)
current = 0
streak_days = days if days[-1][1] else days[:-1]
for _, n in reversed(streak_days):
    if not n:
        break
    current += 1

if not args.stats_only:
    defs = (
        '<defs>'
        '<radialGradient id="blushGlow1" cx="85%" cy="18%" r="55%">'
        '<stop offset="0%" stop-color="#fbcfe8" stop-opacity="0.72"/>'
        '<stop offset="100%" stop-color="#fff7f9" stop-opacity="0"/>'
        '</radialGradient>'
        '<radialGradient id="blushGlow2" cx="18%" cy="88%" r="50%">'
        '<stop offset="0%" stop-color="#f6dfd0" stop-opacity="0.75"/>'
        '<stop offset="100%" stop-color="#fff7f9" stop-opacity="0"/>'
        '</radialGradient>'
        '<linearGradient id="pinkGrad" x1="0%" y1="0%" x2="100%" y2="0%">'
        '<stop offset="0%" stop-color="#ec4899"/>'
        '<stop offset="100%" stop-color="#c67658"/>'
        '</linearGradient>'
        '</defs>'
    )
    h = defs + card_frame(880, 420, CREAM, BORDER)
    h += rect(1, 1, 878, 418, 'url(#blushGlow1)', 18)
    h += rect(1, 1, 878, 418, 'url(#blushGlow2)', 18)

    # Polka-dot pastel backdrop on right
    for gx in range(510, 860, 26):
        for gy in range(44, 390, 26):
            h += f'<circle cx="{gx}" cy="{gy}" r="1.4" fill="#f3c6d6" opacity="0.65"/>'

    # Cute pastel eyebrow pill
    h += rect(46, 38, 254, 26, '#fce7f3', 13, f'stroke="#f9a8d4" stroke-width="1"')
    h += tx(62, 55, '✿  AI, DATA & SYSTEMS ENGINEER', 11, BERRY, 'mono', 'letter-spacing="1.1"')

    # Twinkling sparkles around name
    h += sparkle(420, 118, 9, SOFT_PINK, 0.2)
    h += sparkle(442, 146, 5.5, CARAMEL, 0.9)
    h += sparkle(385, 255, 7, PINK, 1.4)

    # Editorial serif name
    h += tx(44, 184, 'Anushka', 112, COCOA, 'serif', f'{anim("r", .12)} letter-spacing="-2.5"')
    h += f'<g class="glow">{tx(44, 282, "Dhiman", 112, "url(#pinkGrad)", "serif", f"{anim("r", .26)} font-style=\042italic\042 letter-spacing=\042-2.5\042")}</g>'
    h += tx(48, 332, 'Evaluation-driven AI systems, AST firewalls,', 19, '#5e4349')
    h += tx(48, 358, 'and deterministic data pipelines.', 19, '#5e4349')

    # Cute rounded CTA pill
    h += rect(48, 376, 256, 28, '#ffe4ef', 14, f'stroke="{SOFT_PINK}" stroke-width="1.2"')
    h += tx(65, 394, 'Explore 13+ shipped systems ↗', 12, BERRY, 'mono')

    # Right: Pastel "SYSTEMS ATELIER" Topology card
    h += rect(495, 42, 345, 336, '#ffffff', 16, f'stroke="{BORDER}" stroke-width="1.2" fill-opacity="0.92"')
    h += tx(517, 68, '✿ SYSTEMS ATELIER', 11, BERRY, 'mono', 'letter-spacing="1.4"')
    h += tx(818, 68, 'LIVE', 10, SAGE, 'mono', 'text-anchor="end" letter-spacing="1.2"')
    h += f'<path d="M517 82h301" stroke="{BORDER}"/>'

    edges = [
        ('M588 134 L682 134', SOFT_PINK),
        ('M682 134 L750 134', BERRY),
        ('M667 166 L667 210', CARAMEL),
        ('M588 242 L682 242', PINK),
        ('M667 274 L667 314', SAGE),
    ]
    for path_d, col in edges:
        h += f'<path d="{path_d}" stroke="{col}" stroke-width="1.8" stroke-opacity="0.65" class="flow"/>'

    nodes = [
        (518, 104, 114, 58, 'INGEST', 'AST · FAISS', BLUSH, '#f9a8d4', BERRY, .30),
        (706, 104, 114, 58, 'REASON', 'LangGraph', LATTE, LATTE_BORDER, CARAMEL, .45),
        (518, 212, 114, 58, 'GUARD', 'sqlglot · RFC', ROSE_CARD, '#f4a5be', PINK, .60),
        (706, 212, 114, 58, 'STORE', 'DuckDB · S3', '#eef7f2', '#b9dfc9', SAGE, .75),
    ]
    for nx, ny, nw, nh, tag, sub, nbg, nborder, ncol, delay in nodes:
        h += f'<g {anim("r", delay)}>'
        h += rect(nx, ny, nw, nh, nbg, 12, f'stroke="{nborder}" stroke-width="1.2"')
        h += tx(nx + 14, ny + 23, tag, 10, ncol, 'mono', 'letter-spacing="1.1"')
        h += tx(nx + 14, ny + 43, sub, 12, COCOA, 'sans', 'font-weight="600"')
        h += '</g>'

    h += f'<g {anim("r", .90)}>'
    h += rect(518, 306, 302, 52, '#fff5f8', 12, f'stroke="#f9a8d4" stroke-width="1.2"')
    h += tx(534, 327, '✦ VERIFIED BENCHMARKS', 10, BERRY, 'mono', 'letter-spacing="1.1"')
    h += tx(534, 346, '100% Eval  ·  0.24ms p99  ·  94.8% CI Saved', 12, COCOA, 'sans')
    h += '</g>'

    svg(
        'hero',
        880,
        420,
        h,
        'Anushka Dhiman — AI, Data & Systems Engineer',
        'Pastel pink and warm cocoa editorial hero card with animated systems atelier.',
    )

# Heatmap (blush cream + baby-pink to berry-rose scale)
g = card_frame(880, 245, CREAM, BORDER, SOFT_PINK)
g += tx(43, 60, f'{total:,} contributions', 36, COCOA, 'serif', anim('r', .7))
g += tx(836, 60, f'PUBLIC GITHUB • {last.strftime("%d %b %Y").upper()}', 12, MUTED, 'mono', 'text-anchor="end" letter-spacing="1"')
palette = ['#f4e4ea', '#fbcfe8', '#f9a8d4', '#f472b6', '#db2777']
baseline = first - dt.timedelta(days=(first.weekday() + 1) % 7)
for day, n in days:
    idx = (day - baseline).days
    col, row = divmod(idx, 7)
    level = 0 if not n else 1 if n < 3 else 2 if n < 5 else 3 if n < 9 else 4
    g += rect(44 + 15 * col, 85 + 15 * row, 12, 12, palette[level], 4, anim('a', .85 + col * .013 + row * .012))[:-2] + f'><title>{day}: {n}</title></rect>'
for m in range(1, last.month + 1):
    day = dt.date(first.year, m, 1)
    g += tx(44 + ((day - baseline).days // 7) * 15, 216, calendar.month_abbr[m], 11, MUTED, 'mono')
g += tx(706, 235, 'less', 10, MUTED, 'mono')
for i, c in enumerate(palette):
    g += rect(736 + 15 * i, 225, 12, 12, c, 4)
g += tx(818, 235, 'more', 10, MUTED, 'mono')
svg('heatmap', 880, 245, g, f'{total} public GitHub contributions in {first.year}', f'As of {last.isoformat()}')

# Activity chart (warm blush cream + cocoa & pink bars)
counts = [sum(n for t, n in days if t.month == m) for m in range(1, 13)]
bestmonth = max(range(12), key=counts.__getitem__)
a = card_frame(880, 340, CREAM, BORDER, CARAMEL)
a += tx(40, 49, f'✿ {first.year} TELEMETRY', 12, MUTED, 'mono', 'letter-spacing="1.2"')
a += tx(40, 103, f'{total:,} contributions', 43, COCOA, 'serif', anim('r', 1.4))
for j, count in enumerate(counts):
    x = 40 + 47.5 * j
    height = max(5, round(125 * count / max(1, max(counts))))
    bar_fill = PINK if j == bestmonth else '#c99ba6' if count else '#f1dce3'
    a += rect(x, 290 - height, 36, height, bar_fill, 6, anim('b', 1.6 + .05 * j))
    a += tx(x + 18, 313, calendar.month_abbr[j + 1], 11, MUTED, 'mono', 'text-anchor="middle"')
    if j == bestmonth:
        a += tx(x + 18, 280 - height, str(count), 11, PINK, 'mono', 'text-anchor="middle"')
a += f'<path d="M616 67v243" stroke="{BORDER}"/>'
for k, (value, label, accent_c) in enumerate([
    (f'{current}d / {best}d', 'current / best streak', PINK),
    (active, 'active days', BERRY),
    (peak, 'contributions on busiest day', CARAMEL),
]):
    yy = 104 + k * 92
    a += tx(649, yy, value, 40, accent_c if k == 0 else COCOA, 'serif', anim('r', 1.9 + .16 * k))
    a += tx(650, yy + 24, label, 13, MUTED)
svg(
    'activity',
    880,
    340,
    a,
    f'{total} contributions, {active} active days, {peak} on busiest day',
    f'{current}-day current streak and {best}-day best streak; public data.',
)

if not args.stats_only:
    # 3 Highlight metric cards (Baby Pink, Warm Latte, Blush Rose)
    for k, (name, bg, border, accent, category, big, unit, unit_x, lines) in enumerate([
        (
            'build',
            BLUSH,
            '#f9a8d4',
            BERRY,
            '✦ SYSTEMS',
            '13',
            'shipped',
            96,
            ['AI agents, AST firewalls, AWS', 'lakehouses & quant tools', 'deployed live on Vercel.'],
        ),
        (
            'review',
            LATTE,
            LATTE_BORDER,
            CARAMEL,
            '✿ OPEN SOURCE',
            '07',
            'upstream PRs',
            98,
            ['Merged in SQLFluff; active', 'in Hugging Face, Langfuse,', 'Dagster & SymPy.'],
        ),
        (
            'frontend',
            ROSE_CARD,
            '#f4a5be',
            PINK,
            '✧ BENCHMARKS',
            '94',
            '% CI saved',
            98,
            ['ImpactLens: Python AST +', 'DuckDB test selection with', '100% mutant recall.'],
        ),
    ]):
        b = (
            card_frame(284, 210, bg, border)
            + tx(24, 38, category, 12, accent, 'mono', 'letter-spacing="1.2"')
            + tx(258, 38, '↗', 17, accent, 'mono', 'text-anchor="end"')
        )
        if not STATIC:
            for frame in range(9):
                value = round(int(big) * frame / 9)
                b += tx(
                    23,
                    115,
                    str(value).zfill(2) if big.startswith('0') else value,
                    71,
                    COCOA,
                    'serif',
                    anim('count-frame', 2.4 + k * .22 + frame * .065),
                )
        b += tx(23, 115, big, 71, COCOA, 'serif', anim('count-final', 2.4 + k * .22 + 9 * .065))
        b += tx(unit_x, 113, unit, 24, accent, 'serif', 'font-style="italic"')
        for i, l in enumerate(lines):
            b += tx(24, 148 + 20 * i, l, 13.5, '#5e4349')
        svg(name, 284, 210, f'<g {anim("t", 2.25 + k * .22)}>{b}</g>', category + ' — ' + big + ' ' + unit, ' '.join(lines))

    # 4 Flagship Systems (2x2 grid, soft pastel cards with cute sparkle badges)
    for k, (name, tag, headline, badge, bg, border, accent, copy, tags) in enumerate([
        (
            'peopleops',
            '01 / AI & SAFETY',
            'PeopleOps Copilot',
            '✦ 100% EVAL',
            CREAM,
            BORDER,
            PINK,
            ['Hybrid BM25 + FAISS RAG with 0 hallucinations on 50 evals,', 'name/gender bias audit, and sqlglot AST safety gate.'],
            'PYTHON • LANGGRAPH • FASTAPI • DUCKDB',
        ),
        (
            'impactlens',
            '02 / DEVTOOLS & CI',
            'ImpactLens',
            '✦ 94.8% SAVED',
            LATTE,
            LATTE_BORDER,
            CARAMEL,
            ['SHA-256 cached Python AST (8.8 ms) + coverage.py graph in DuckDB', 'with diff-scoped mutation testing and 100% mutant recall.'],
            'PYTHON • AST • DUCKDB • NEXT.JS',
        ),
        (
            'ap2guard',
            '03 / SECURITY',
            'AP2-Guard',
            '✦ 0.24 ms P99',
            BLUSH,
            '#f9a8d4',
            BERRY,
            ['Zero-LLM deterministic AST-diff payment firewall validating', 'CartMandate vs IntentSpec with 100% prompt-injection recall.'],
            'PYTHON • FASTAPI • RFC 8785 • NEXT.JS',
        ),
        (
            'sentinelsql',
            '04 / SQL FIREWALL',
            'SentinelSQL',
            '✦ 0/15 BYPASSES',
            CREAM,
            BORDER,
            BERRY,
            ['Fail-closed sqlglot AST Text-to-SQL firewall; lifted Qwen2.5-7B', 'valid SQL from 74% to 88% across 65 financial cases.'],
            'PYTHON • SQLGLOT • DUCKDB • TYPESCRIPT',
        ),
    ]):
        b = (
            card_frame(430, 210, bg, border, accent)
            + tx(24, 38, tag, 11, MUTED, 'mono', 'letter-spacing="1.1"')
            + rect(286, 20, 122, 24, '#ffffff', 12, f'stroke="{accent}" stroke-width="1"')
            + tx(347, 36, badge, 10, accent, 'mono', 'text-anchor="middle" letter-spacing="0.6"')
            + tx(24, 92, headline, 38, COCOA, 'serif')
        )
        for i, l in enumerate(copy):
            b += tx(24, 128 + 20 * i, l, 13, '#5e4349')
        b += tx(24, 186, tags, 10.5, accent, 'mono', 'letter-spacing="0.6"')
        b += tx(406, 186, '↗', 15, MUTED, 'mono', 'text-anchor="end"')
        svg(name, 430, 210, f'<g {anim("r", 2.9 + k * .12)}>{b}</g>', headline, ' '.join(copy))

    # Tech stack (3-column pastel cream composite)
    tech_cards = [
        ('tech-ai', 'AI & agents', BLUSH, '#f9a8d4', BERRY, ['Python · LangGraph · LangChain', 'FAISS · RAG · Evals · PyTorch']),
        ('tech-data', 'Data & cloud', LATTE, LATTE_BORDER, CARAMEL, ['DuckDB · pgvector · PySpark', 'AWS Glue · Athena · Terraform']),
        ('tech-web', 'Web & systems', CREAM, BORDER, PINK, ['TypeScript · Next.js · FastAPI', 'Docker · Pytest · sqlglot AST']),
    ]
    composite = ''
    for i, (key, title, bg, border, accent, lines) in enumerate(tech_cards):
        inner = (
            card_frame(284, 210, bg, border)
            + tx(22, 38, '✿ TECH STACK', 11, accent, 'mono', 'letter-spacing="1.1"')
            + tx(22, 100, title, 38, COCOA, 'serif')
        )
        for j, line in enumerate(lines):
            inner += tx(22, 145 + 24 * j, line, 13.5, '#5e4349')
        inner_g = f'<g {anim("r", 3.4 + i * .10)}>{inner}</g>'
        svg(key, 284, 210, inner_g, title, ', '.join(lines))
        composite += f'<svg x="{i * 292}" y="0" width="284" height="210" viewBox="0 0 284 210">{inner_g}</svg>'
    svg('tech-stack', 868, 210, composite, 'Tech stack', 'AI & agents, Data & cloud, Web & systems')

    # Contact cards (Baby Pink & Warm Cocoa-Latte)
    for i, (key, title, desc, bg, border, accent) in enumerate([
        ('contact-email', 'Email', 'anushkadhiman101@gmail.com', BLUSH, '#f9a8d4', BERRY),
        ('contact-linkedin', 'LinkedIn', 'Anushka Dhiman', LATTE, LATTE_BORDER, CARAMEL),
    ]):
        b = (
            card_frame(430, 117, bg, border)
            + tx(24, 30, '✿ CONTACT ME', 11, accent, 'mono', 'letter-spacing="1.1"')
            + tx(24, 68, title, 38, COCOA, 'serif')
            + tx(24, 96, desc, 14.5, '#5e4349')
            + tx(404, 36, '↗', 18, accent, 'mono', 'text-anchor="end"')
        )
        svg(key, 430, 117, f'<g {anim("r", 3.6 + i * .12)}>{b}</g>', title, desc)

    # Open-source cards (alternating pastel Baby Pink, Latte, Blush Cream with status pills)
    entries = json.loads((DATA / 'contributions-showcase.json').read_text(encoding='utf-8'))
    card_styles = [
        (BLUSH, '#f9a8d4'),
        (LATTE, LATTE_BORDER),
        (CREAM, BORDER),
    ]
    for idx, (key, title, kind, detail, _) in enumerate(entries):
        bg, border = card_styles[idx % 3]
        pill_c = SAGE if 'MERGED' in kind else PINK if 'OPEN' in kind else CARAMEL
        icon = '✿ ' if 'MERGED' in kind else '✦ ' if 'OPEN' in kind else '• '
        label = icon + kind
        b = card_frame(284, 210, bg, border)
        b += rect(22, 22, len(label) * 7.5 + 18, 22, '#ffffff', 11, f'stroke="{pill_c}" stroke-width="1"')
        b += tx(31, 37, label, 10, pill_c, 'mono', 'letter-spacing="0.7"')
        b += tx(261, 38, '↗', 16, MUTED, 'mono', 'text-anchor="end"')
        b += tx(22, 106, title, 32 if len(title) > 14 else 38, COCOA, 'serif')
        b += tx(22, 154, detail, 13, '#5e4349')
        svg('oss-' + key, 284, 210, f'<g {anim("r", 3.2 + idx * .06)}>{b}</g>', title + ' — ' + kind, detail)
