"""Generate clean, understated dark-mode SVG assets for github.com/anushkaaa26."""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from datetime import datetime, timezone
import html
import json
import os
from pathlib import Path
import urllib.request

ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = ROOT / "assets"

GRAPHQL_QUERY = """
{
  user(login: "anushkaaa26") {
    repositories(first: 100, isFork: false, privacy: PUBLIC, ownerAffiliations: OWNER, orderBy: {field: PUSHED_AT, direction: DESC}) {
      totalCount
      nodes {
        name
        homepageUrl
        primaryLanguage { name color }
      }
    }
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            contributionCount
            date
          }
        }
      }
    }
  }
}
"""


@dataclass(frozen=True)
class RepoCard:
    filename: str
    name: str
    summary_1: str
    summary_2: str
    language: str
    lang_color: str
    stack: str
    has_live: bool


FEATURED_REPOS: list[RepoCard] = [
    RepoCard(
        filename="card-impactlens.svg",
        name="impactlens",
        summary_1="Deterministic change-impact test selection using",
        summary_2="AST + coverage graphs, AST mutator, and flake isolation.",
        language="Python",
        lang_color="#3572A5",
        stack="DuckDB · FastAPI · Next.js",
        has_live=True,
    ),
    RepoCard(
        filename="card-peopleops.svg",
        name="peopleops-copilot",
        summary_1="Evaluation-backed HR lifecycle workbench with",
        summary_2="hybrid RAG, PII redaction, and governed SQL checks.",
        language="Python",
        lang_color="#3572A5",
        stack="LangGraph · DuckDB · Next.js",
        has_live=True,
    ),
    RepoCard(
        filename="card-sentinelsql.svg",
        name="sentinel-sql",
        summary_1="Governed financial Text-to-SQL agent and 65-case",
        summary_2="red-teaming suite enforced via sqlglot AST rules.",
        language="TypeScript",
        lang_color="#3178C6",
        stack="TypeScript · sqlglot · Evals",
        has_live=True,
    ),
    RepoCard(
        filename="card-ap2guard.svg",
        name="ap2-guard",
        summary_1="Semantic payment authorization proxy and intent",
        summary_2="firewall with deterministic AST-diff verification.",
        language="TypeScript",
        lang_color="#3178C6",
        stack="FastAPI · Stripe · Next.js",
        has_live=True,
    ),
    RepoCard(
        filename="card-opspilot.svg",
        name="Ops-Pilot",
        summary_1="Banking AIOps incident workbench combining RCA",
        summary_2="workflows, Presidio PII redaction, and audit logs.",
        language="Python",
        lang_color="#3572A5",
        stack="FastAPI · LangGraph · Next.js",
        has_live=True,
    ),
    RepoCard(
        filename="card-vizexperts.svg",
        name="vizexperts-inspection",
        summary_1="Zero-shot CAD-to-Real visual inspection pipeline",
        summary_2="using SIFT/ORB, USAC_MAGSAC, and ECC alignment.",
        language="Python",
        lang_color="#3572A5",
        stack="Python · OpenCV · 6-DoF",
        has_live=False,
    ),
]


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def fetch_github_data(cached_json: Path | None = None) -> dict:
    if cached_json and cached_json.is_file():
        return json.loads(cached_json.read_text(encoding="utf-8"))

    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if not token:
        raise RuntimeError("Set GITHUB_TOKEN or provide GITHUB_DATA_JSON.")
    payload = json.dumps({"query": GRAPHQL_QUERY}).encode("utf-8")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=payload,
        headers={
            "Authorization": f"bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "anushkaaa26-profile-sync",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def build_repo_card(card: RepoCard) -> str:
    accents = {
        "impactlens": "#22D3EE",
        "peopleops-copilot": "#A855F7",
        "sentinel-sql": "#10B981",
        "ap2-guard": "#F43F5E",
        "Ops-Pilot": "#F59E0B",
        "vizexperts-inspection": "#EC4899",
    }
    accent = accents.get(card.name, "#60A5FA")
    status_badge = (
        f'<rect x="462" y="18" width="54" height="20" rx="10" fill="#0F172A" stroke="{accent}" stroke-width="0.9"/>'
        f'<text x="489" y="31.5" text-anchor="middle" fill="{accent}" font-size="10.5" font-weight="700" '
        'font-family="ui-monospace, SFMono-Regular, Menlo, monospace">LIVE &#8599;</text>'
        if card.has_live
        else f'<rect x="462" y="18" width="54" height="20" rx="10" fill="#0F172A" stroke="{accent}" stroke-width="0.9"/>'
        f'<text x="489" y="31.5" text-anchor="middle" fill="{accent}" font-size="10.5" font-weight="700" '
        'font-family="ui-monospace, SFMono-Regular, Menlo, monospace">REPO &#8599;</text>'
    )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="540" height="148" viewBox="0 0 540 148" role="img" aria-label="{esc(card.name)}">
  <rect x="0.75" y="0.75" width="538.5" height="146.5" rx="12" fill="#0D1224" stroke="#2D3558" stroke-width="1.1"/>
  <rect x="0.75" y="14" width="4" height="120" rx="2" fill="{accent}"/>

  <!-- Subtle GitHub repo icon -->
  <path d="M24 22.5A1.5 1.5 0 0125.5 21h9a1.5 1.5 0 011.5 1.5v12a.5.5 0 01-.75.43L30 31.8l-5.25 3.13A.5.5 0 0124 34.5v-12z"
        fill="none" stroke="{accent}" stroke-width="1.4" stroke-linejoin="round"/>

  <text x="45" y="34" fill="#F8FAFC" font-size="16" font-weight="700"
        font-family="ui-sans-serif, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif">{esc(card.name)}</text>

  {status_badge}

  <text x="24" y="68" fill="#94A3B8" font-size="13" font-weight="400"
        font-family="ui-sans-serif, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif">{esc(card.summary_1)}</text>
  <text x="24" y="88" fill="#94A3B8" font-size="13" font-weight="400"
        font-family="ui-sans-serif, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif">{esc(card.summary_2)}</text>

  <circle cx="30" cy="122" r="4.5" fill="{card.lang_color}"/>
  <text x="41" y="126" fill="#E2E8F0" font-size="12" font-weight="600"
        font-family="ui-sans-serif, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif">{esc(card.language)}</text>

  <text x="514" y="126" text-anchor="end" fill="#64748B" font-size="11.5" font-weight="500"
        font-family="ui-monospace, SFMono-Regular, Menlo, monospace">{esc(card.stack)}</text>
</svg>
"""


def build_activity_svg(data: dict) -> str:
    user = data["data"]["user"]
    repos = user["repositories"]["nodes"]
    cal = user["contributionsCollection"]["contributionCalendar"]
    total_contrib = int(cal["totalContributions"])
    total_repos = int(user["repositories"]["totalCount"])
    weeks = cal["weeks"][-48:]

    live_count = sum(
        1
        for r in repos
        if r.get("homepageUrl") and "github.com/anushkaaa26" not in r["homepageUrl"]
    )

    # Neon Prism contribution ramp (Cyan -> Violet -> Magenta)
    def cell_color(count: int) -> str:
        if count <= 0:
            return "#161B2E"
        if count <= 2:
            return "#0E7490"
        if count <= 5:
            return "#06B6D4"
        if count <= 9:
            return "#8B5CF6"
        return "#EC4899"

    cells: list[str] = []
    start_x = 24
    start_y = 58
    step = 14
    size = 10
    for w_idx, week in enumerate(weeks):
        x = start_x + w_idx * step
        for d_idx, day in enumerate(week["contributionDays"]):
            y = start_y + d_idx * step
            c = cell_color(int(day["contributionCount"]))
            cells.append(
                f'<rect x="{x}" y="{y}" width="{size}" height="{size}" rx="2" fill="{c}"/>'
            )

    lang_counts: Counter[str] = Counter()
    for r in repos:
        pl = r.get("primaryLanguage")
        lang_counts[pl["name"] if pl else "Other"] += 1

    py_cnt = lang_counts.get("Python", 0)
    ts_cnt = lang_counts.get("TypeScript", 0)
    nb_cnt = lang_counts.get("Jupyter Notebook", 0)
    other_cnt = max(0, sum(lang_counts.values()) - py_cnt - ts_cnt - nb_cnt)
    denom = max(1, py_cnt + ts_cnt + nb_cnt + other_cnt)

    langs = [
        ("Python", py_cnt, "#3572A5"),
        ("TypeScript", ts_cnt, "#3178C6"),
        ("Jupyter", nb_cnt, "#D29922"),
        ("Other", other_cnt, "#8B949E"),
    ]

    bar_x = 744
    bar_y = 92
    bar_w = 344
    segs: list[str] = []
    cx = float(bar_x)
    for idx, (_, cnt, color) in enumerate(langs):
        w = (cnt / denom) * bar_w
        if idx == len(langs) - 1:
            w = (bar_x + bar_w) - cx
        if w > 0:
            segs.append(
                f'<rect x="{cx:.1f}" y="{bar_y}" width="{max(2.0, w):.1f}" height="8" fill="{color}"/>'
            )
            cx += w

    legend: list[str] = []
    ly = 126
    for lname, cnt, color in langs:
        legend.append(
            f'<circle cx="750" cy="{ly - 4}" r="4" fill="{color}"/>'
            f'<text x="762" y="{ly}" fill="#C9D1D9" font-size="12" font-weight="500" '
            f'font-family="ui-sans-serif, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif">{esc(lname)}</text>'
            f'<text x="1088" y="{ly}" text-anchor="end" fill="#8B949E" font-size="12" '
            f'font-family="ui-monospace, SFMono-Regular, Menlo, monospace">{cnt}</text>'
        )
        ly += 21

    synced = datetime.now(timezone.utc).strftime("%b %d, %Y")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="214" viewBox="0 0 1120 214" role="img" aria-label="GitHub Activity and Repository Languages">
  <defs>
    <clipPath id="langClip">
      <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="8" rx="4"/>
    </clipPath>
  </defs>

  <rect x="0.75" y="0.75" width="1118.5" height="212.5" rx="10" fill="#161B22" stroke="#30363D" stroke-width="1"/>

  <!-- Left: Contribution Matrix -->
  <text x="24" y="36" fill="#F0F6FC" font-size="14" font-weight="600"
        font-family="ui-sans-serif, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif">
    {total_contrib} contributions in the past year
  </text>
  <text x="692" y="36" text-anchor="end" fill="#6E7681" font-size="11.5"
        font-family="ui-sans-serif, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif">
    Updated {esc(synced)}
  </text>

  {''.join(cells)}

  <!-- Subtle scale -->
  <text x="580" y="186" fill="#6E7681" font-size="11" font-family="ui-sans-serif, sans-serif">Less</text>
  <rect x="610" y="177" width="10" height="10" rx="2" fill="#161B2E"/>
  <rect x="624" y="177" width="10" height="10" rx="2" fill="#0E7490"/>
  <rect x="638" y="177" width="10" height="10" rx="2" fill="#06B6D4"/>
  <rect x="652" y="177" width="10" height="10" rx="2" fill="#8B5CF6"/>
  <rect x="666" y="177" width="10" height="10" rx="2" fill="#EC4899"/>
  <text x="684" y="186" fill="#6E7681" font-size="11" font-family="ui-sans-serif, sans-serif">More</text>

  <!-- Hairline Divider -->
  <line x1="718" y1="22" x2="718" y2="192" stroke="#30363D" stroke-width="1"/>

  <!-- Right: Summary & Primary Languages -->
  <text x="744" y="36" fill="#F0F6FC" font-size="14" font-weight="600"
        font-family="ui-sans-serif, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif">
    Repositories
  </text>
  <text x="744" y="64" fill="#C9D1D9" font-size="12.5" font-weight="500"
        font-family="ui-sans-serif, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif">
    {total_repos} original public  ·  {live_count} live deployments
  </text>

  <g clip-path="url(#langClip)">
    {''.join(segs)}
  </g>

  {''.join(legend)}
</svg>
"""


def main() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    # Remove legacy bloated SVGs if present
    for old in (
        "kpi-bento.svg",
        "activity-and-stack.svg",
        "card-truehire.svg",
        "card-aegismm.svg",
    ):
        old_path = ASSETS_DIR / old
        if old_path.is_file():
            old_path.unlink()

    cache_env = os.environ.get("GITHUB_DATA_JSON")
    cached = Path(cache_env) if cache_env else None
    data = fetch_github_data(cached)

    (ASSETS_DIR / "activity.svg").write_text(build_activity_svg(data), encoding="utf-8")
    for card in FEATURED_REPOS:
        (ASSETS_DIR / card.filename).write_text(build_repo_card(card), encoding="utf-8")

    print(f"Generated {1 + len(FEATURED_REPOS)} minimal dark SVGs in {ASSETS_DIR}")


if __name__ == "__main__":
    main()
