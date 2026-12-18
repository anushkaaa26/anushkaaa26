"""Generate custom dark-UI SVG cards for github.com/anushkaaa26 from live GitHub GraphQL stats."""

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
        description
        homepageUrl
        url
        stargazerCount
        forkCount
        pushedAt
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
class RepoCardSpec:
    filename: str
    title: str
    subtitle: str
    line1: str
    line2: str
    lang: str
    lang_color: str
    tag: str
    is_live: bool
    is_hero: bool
    accent_from: str
    accent_to: str
    icon_kind: str


FEATURED_CARDS: list[RepoCardSpec] = [
    RepoCardSpec(
        filename="card-impactlens.svg",
        title="impactlens",
        subtitle="Test Impact Engine",
        line1="Deterministic AST + DuckDB coverage test selector",
        line2="5-op AST mutator, flake verifier & Next.js control plane",
        lang="Python + Next.js",
        lang_color="#3572A5",
        tag="94.8% CI saved",
        is_live=True,
        is_hero=True,
        accent_from="#2563EB",
        accent_to="#1D4ED8",
        icon_kind="target",
    ),
    RepoCardSpec(
        filename="card-peopleops.svg",
        title="peopleops-copilot",
        subtitle="AI HR Workbench",
        line1="Privacy-first AI HR & lifecycle workbench on LangGraph",
        line2="Hybrid RAG, PII redaction, bias audits & SentinelSQL",
        lang="Python + Next.js",
        lang_color="#3572A5",
        tag="Eval-backed",
        is_live=True,
        is_hero=True,
        accent_from="#4F46E5",
        accent_to="#2563EB",
        icon_kind="shield",
    ),
    RepoCardSpec(
        filename="card-sentinelsql.svg",
        title="sentinel-sql",
        subtitle="Governed Text-to-SQL",
        line1="Financial Text-to-SQL agent & 65-case red-team bench",
        line2="Deterministic sqlglot AST policy & schema enforcement",
        lang="TypeScript",
        lang_color="#3178C6",
        tag="65-case eval",
        is_live=True,
        is_hero=False,
        accent_from="#A855F7",
        accent_to="#7C3AED",
        icon_kind="database",
    ),
    RepoCardSpec(
        filename="card-ap2guard.svg",
        title="ap2-guard",
        subtitle="Payment Firewall",
        line1="Semantic payment firewall & delegated auth proxy",
        line2="WYSIWYS AST-diff engine — 0 LLMs in decision path",
        lang="TypeScript + FastAPI",
        lang_color="#3178C6",
        tag="p99 0.24 ms",
        is_live=True,
        is_hero=False,
        accent_from="#10B981",
        accent_to="#06B6D4",
        icon_kind="lock",
    ),
    RepoCardSpec(
        filename="card-opspilot.svg",
        title="Ops-Pilot",
        subtitle="Banking AIOps",
        line1="Regulated banking AIOps & root-cause workbench",
        line2="Presidio PII redaction, RBAC & SHA-256 audit chains",
        lang="Python + Next.js",
        lang_color="#3572A5",
        tag="Human gates",
        is_live=True,
        is_hero=False,
        accent_from="#EC4899",
        accent_to="#8B5CF6",
        icon_kind="pulse",
    ),
    RepoCardSpec(
        filename="card-truehire.svg",
        title="TrueHire",
        subtitle="Ghost-Job Detector",
        line1="Job-search agent scoring ghost-job risk via hybrid search",
        line2="BM25 + pgvector retrieval, FastAPI & scorer evals",
        lang="Python",
        lang_color="#3572A5",
        tag="Hybrid RAG",
        is_live=True,
        is_hero=False,
        accent_from="#38BDF8",
        accent_to="#3B82F6",
        icon_kind="search",
    ),
    RepoCardSpec(
        filename="card-aegismm.svg",
        title="aegis-mm-yubi",
        subtitle="Zero-Trust Quant",
        line1="Adverse-selection-aware market-making risk shield",
        line2="Guards against latency snipers & degraded feeds",
        lang="Python",
        lang_color="#3572A5",
        tag="Deterministic",
        is_live=False,
        is_hero=False,
        accent_from="#F59E0B",
        accent_to="#EF4444",
        icon_kind="chart",
    ),
    RepoCardSpec(
        filename="card-vizexperts.svg",
        title="vizexperts-inspection",
        subtitle="CAD-to-Real CV",
        line1="Zero-shot CAD-to-Real visual inspection pipeline",
        line2="SIFT/ORB + USAC_MAGSAC + ECC & 6-DoF metrology",
        lang="Python + OpenCV",
        lang_color="#3572A5",
        tag="6-DoF Metrology",
        is_live=False,
        is_hero=False,
        accent_from="#06B6D4",
        accent_to="#3B82F6",
        icon_kind="cube",
    ),
]


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def fetch_github_data(cached_json: Path | None = None) -> dict:
    if cached_json and cached_json.is_file():
        return json.loads(cached_json.read_text(encoding="utf-8"))

    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if not token:
        raise RuntimeError("Set GITHUB_TOKEN or provide cached_json path.")
    payload = json.dumps({"query": GRAPHQL_QUERY}).encode("utf-8")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=payload,
        headers={
            "Authorization": f"bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "anushkaaa26-profile-generator",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def _card_icon(kind: str, stroke: str = "#FFFFFF") -> str:
    if kind == "target":
        return (
            f'<circle cx="12" cy="12" r="8" fill="none" stroke="{stroke}" stroke-width="1.8"/>'
            f'<circle cx="12" cy="12" r="3.5" fill="none" stroke="{stroke}" stroke-width="1.8"/>'
            f'<path d="M12 2v3M12 19v3M2 12h3M19 12h3" stroke="{stroke}" stroke-width="1.8" stroke-linecap="round"/>'
        )
    if kind == "shield":
        return (
            f'<path d="M12 3l7 3v5c0 4.6-3 8.2-7 9.5C8 19.2 5 15.6 5 11V6l7-3z" '
            f'fill="none" stroke="{stroke}" stroke-width="1.8" stroke-linejoin="round"/>'
            f'<path d="M9.5 12l1.8 1.8 3.5-3.6" fill="none" stroke="{stroke}" stroke-width="1.8" stroke-linecap="round"/>'
        )
    if kind == "database":
        return (
            f'<ellipse cx="12" cy="6.5" rx="7" ry="2.8" fill="none" stroke="{stroke}" stroke-width="1.8"/>'
            f'<path d="M5 6.5v5.5c0 1.5 3.1 2.8 7 2.8s7-1.3 7-2.8V6.5M5 12v5.5c0 1.5 3.1 2.8 7 2.8s7-1.3 7-2.8V12" '
            f'fill="none" stroke="{stroke}" stroke-width="1.8"/>'
        )
    if kind == "lock":
        return (
            f'<rect x="5" y="11" width="14" height="9" rx="2.5" fill="none" stroke="{stroke}" stroke-width="1.8"/>'
            f'<path d="M8 11V7.8a4 4 0 018 0V11" fill="none" stroke="{stroke}" stroke-width="1.8" stroke-linecap="round"/>'
        )
    if kind == "pulse":
        return (
            f'<path d="M3 12h4l2.5-6 4 12 2.5-6h5" fill="none" stroke="{stroke}" '
            f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
        )
    if kind == "search":
        return (
            f'<circle cx="10.5" cy="10.5" r="6" fill="none" stroke="{stroke}" stroke-width="1.8"/>'
            f'<path d="M15 15l5 5" stroke="{stroke}" stroke-width="1.8" stroke-linecap="round"/>'
        )
    if kind == "chart":
        return (
            f'<path d="M4 19h16M6 15l4-4 3 3 5-6" fill="none" stroke="{stroke}" '
            f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
        )
    return (
        f'<path d="M12 3l8 4.5v9L12 21l-8-4.5v-9L12 3z" fill="none" stroke="{stroke}" stroke-width="1.8" stroke-linejoin="round"/>'
        f'<path d="M12 12l8-4.5M12 12v9M12 12L4 7.5" fill="none" stroke="{stroke}" stroke-width="1.6"/>'
    )


def build_hero_banner(live_count: int) -> str:
    chips = [
        "Python",
        "TypeScript",
        "LangGraph",
        "FastAPI",
        "DuckDB",
        "Next.js 15",
        "PostgreSQL",
        "PyTorch",
    ]
    chip_svgs = []
    cx = 40
    for ch in chips:
        w = len(ch) * 7.6 + 24
        chip_svgs.append(
            f'<rect x="{cx}" y="208" width="{w:.0f}" height="28" rx="8" fill="#232634" stroke="#34384B" stroke-width="1"/>'
            f'<text x="{cx + w/2:.1f}" y="226" text-anchor="middle" fill="#D1D5DB" font-size="11.5" font-weight="600" '
            f'font-family="ui-sans-serif, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif">{esc(ch)}</text>'
        )
        cx += int(w) + 8

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="264" viewBox="0 0 1120 264" role="img" aria-label="Anushka Dhiman Profile Header">
  <defs>
    <linearGradient id="bgGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#14151B"/>
      <stop offset="65%" stop-color="#171923"/>
      <stop offset="100%" stop-color="#1B1F30"/>
    </linearGradient>
    <radialGradient id="cobaltGlow" cx="0.86" cy="0.2" r="0.55">
      <stop offset="0%" stop-color="#3B82F6" stop-opacity="0.24"/>
      <stop offset="55%" stop-color="#8B5CF6" stop-opacity="0.10"/>
      <stop offset="100%" stop-color="#14151B" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="accentPill" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#2563EB"/>
      <stop offset="100%" stop-color="#7C3AED"/>
    </linearGradient>
  </defs>

  <rect x="2" y="2" width="1116" height="260" rx="20" fill="url(#bgGrad)" stroke="#2A2D3A" stroke-width="1.5"/>
  <rect x="2" y="2" width="1116" height="260" rx="20" fill="url(#cobaltGlow)"/>

  <!-- Subtle architectural grid lines -->
  <g stroke="#FFFFFF" stroke-opacity="0.03" stroke-width="1">
    <line x1="0" y1="66" x2="1120" y2="66"/>
    <line x1="0" y1="132" x2="1120" y2="132"/>
    <line x1="0" y1="198" x2="1120" y2="198"/>
    <line x1="680" y1="0" x2="680" y2="264"/>
  </g>

  <!-- Availability pill -->
  <rect x="40" y="34" width="248" height="26" rx="13" fill="#182235" stroke="#2D4A7C" stroke-width="1"/>
  <circle cx="56" cy="47" r="4" fill="#34D399"/>
  <text x="68" y="51" fill="#A7F3D0" font-size="11" font-weight="700" letter-spacing="0.6"
        font-family="ui-monospace, SFMono-Regular, Menlo, monospace">OPEN TO SDE &amp; AI ENGINEER ROLES</text>

  <!-- Display Name & Handle -->
  <text x="40" y="106" fill="#F9FAFB" font-size="38" font-weight="800" letter-spacing="-0.8"
        font-family="ui-sans-serif, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif">Anushka Dhiman</text>
  <text x="360" y="106" fill="#60A5FA" font-size="17" font-weight="600"
        font-family="ui-monospace, SFMono-Regular, Menlo, monospace">— @anushkaaa26</text>

  <!-- Core Engineering Thesis -->
  <text x="40" y="142" fill="#E5E7EB" font-size="16" font-weight="500"
        font-family="ui-sans-serif, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif">
    Agentic AI &amp; Deterministic Systems  ·  <tspan fill="#93C5FD" font-weight="700">Agents propose. Deterministic engines decide.</tspan>
  </text>
  <text x="40" y="168" fill="#9CA3AF" font-size="13.5" font-weight="400"
        font-family="ui-sans-serif, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif">
    B.Tech CSE (AI &amp; ML) · VIT Bhopal '26 · Guarded, eval-backed AI systems
  </text>

  <!-- Tech Chips -->
  {''.join(chip_svgs)}

  <!-- Right System Card (Shot 2 dark recessed panel) -->
  <rect x="708" y="32" width="376" height="200" rx="14" fill="#0F1016" stroke="#282C3C" stroke-width="1.2"/>
  <circle cx="730" cy="54" r="4.5" fill="#EF4444"/>
  <circle cx="745" cy="54" r="4.5" fill="#F59E0B"/>
  <circle cx="760" cy="54" r="4.5" fill="#10B981"/>
  <text x="1064" y="58" text-anchor="end" fill="#6B7280" font-size="11" font-weight="600"
        font-family="ui-monospace, SFMono-Regular, Menlo, monospace">system.status</text>
  <line x1="726" y1="70" x2="1066" y2="70" stroke="#202330" stroke-width="1"/>

  <text x="728" y="98" fill="#60A5FA" font-size="12" font-weight="600" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">focus</text>
  <text x="802" y="98" fill="#E5E7EB" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">TIA · Text-to-SQL · Eval RAG</text>

  <text x="728" y="128" fill="#A78BFA" font-size="12" font-weight="600" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">guards</text>
  <text x="802" y="128" fill="#E5E7EB" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">AST · sqlglot · HMAC · EnergyPlus</text>

  <text x="728" y="158" fill="#34D399" font-size="12" font-weight="600" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">shipped</text>
  <text x="802" y="158" fill="#E5E7EB" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">{live_count} live apps on Vercel / Render</text>

  <rect x="728" y="180" width="338" height="34" rx="8" fill="url(#accentPill)"/>
  <text x="897" y="201" text-anchor="middle" fill="#FFFFFF" font-size="12" font-weight="700"
        font-family="ui-sans-serif, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif">
    Latest Flagships: ImpactLens · PeopleOps · SentinelSQL
  </text>
</svg>
"""


def build_kpi_bento(
    original_repos: int,
    live_apps: int,
    total_contributions: int,
) -> str:
    cards = [
        ("Original Repos", str(original_repos), "Non-fork public code", "#7F74EC", "cube"),
        ("Live Deployments", str(live_apps), "Vercel &amp; Render URLs", "#EB508E", "pulse"),
        ("12m Contributions", str(total_contributions), "Active 53-week streak", "#35B5EA", "chart"),
        ("Core Guardrail", "0 LLM", "Deterministic AST gates", "#35C68B", "shield"),
    ]
    items = []
    w = 262
    gap = 24
    for idx, (label, val, sub, color, icon) in enumerate(cards):
        x = idx * (w + gap)
        items.append(
            f"""
  <g transform="translate({x}, 0)">
    <rect x="1" y="1" width="{w - 2}" height="110" rx="14" fill="#16171E" stroke="#282B36" stroke-width="1.2"/>
    <rect x="18" y="26" width="52" height="52" rx="12" fill="{color}" fill-opacity="0.16" stroke="{color}" stroke-opacity="0.38" stroke-width="1"/>
    <g transform="translate(32, 40)">{_card_icon(icon, stroke=color)}</g>
    <text x="84" y="38" fill="#9CA3AF" font-size="12" font-weight="600"
          font-family="ui-sans-serif, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif">{label}</text>
    <text x="84" y="70" fill="#F9FAFB" font-size="28" font-weight="800"
          font-family="ui-sans-serif, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif">{esc(val)}</text>
    <text x="84" y="92" fill="#6B7280" font-size="11" font-weight="500"
          font-family="ui-sans-serif, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif">{sub}</text>
  </g>"""
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="112" viewBox="0 0 1120 112" role="img" aria-label="GitHub Key Metrics Bento">
{''.join(items)}
</svg>
"""


def build_repo_card(spec: RepoCardSpec) -> str:
    if spec.is_hero:
        bg_def = (
            f'<linearGradient id="cardBg" x1="0" y1="0" x2="1" y2="1">'
            f'<stop offset="0%" stop-color="{spec.accent_from}"/>'
            f'<stop offset="100%" stop-color="{spec.accent_to}"/>'
            f'</linearGradient>'
        )
        fill_attr = "url(#cardBg)"
        border_color = "#60A5FA"
        border_opacity = "0.55"
        title_color = "#FFFFFF"
        sub_color = "#DBEAFE"
        body_color = "#EFF6FF"
        footer_color = "#DBEAFE"
        icon_bg = "#FFFFFF"
        icon_bg_op = "0.18"
        icon_stroke = "#FFFFFF"
        tag_bg = "#0F172A"
        tag_bg_op = "0.35"
        tag_color = "#FFFFFF"
        live_bg = "#ECFDF5"
        live_text = "#065F46"
        dot_color = "#FFFFFF"
    else:
        bg_def = (
            f'<linearGradient id="iconGrad" x1="0" y1="0" x2="1" y2="1">'
            f'<stop offset="0%" stop-color="{spec.accent_from}"/>'
            f'<stop offset="100%" stop-color="{spec.accent_to}"/>'
            f'</linearGradient>'
        )
        fill_attr = "#161821"
        border_color = "#2C303F"
        border_opacity = "1"
        title_color = "#F9FAFB"
        sub_color = "#9CA3AF"
        body_color = "#CBD5E1"
        footer_color = "#9CA3AF"
        icon_bg = "url(#iconGrad)"
        icon_bg_op = "0.18"
        icon_stroke = spec.accent_from
        tag_bg = "#232634"
        tag_bg_op = "1"
        tag_color = "#E2E8F0"
        live_bg = "#064E3B"
        live_text = "#6EE7B7"
        dot_color = spec.lang_color

    live_badge = ""
    if spec.is_live:
        live_badge = (
            f'<rect x="444" y="20" width="76" height="22" rx="11" fill="{live_bg}"/>'
            f'<circle cx="458" cy="31" r="3.2" fill="{live_text}"/>'
            f'<text x="467" y="34.5" fill="{live_text}" font-size="10.5" font-weight="700" '
            f'font-family="ui-sans-serif, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif">LIVE</text>'
        )
    else:
        live_badge = (
            f'<rect x="440" y="20" width="80" height="22" rx="11" fill="{tag_bg}" fill-opacity="{tag_bg_op}"/>'
            f'<text x="480" y="34.5" text-anchor="middle" fill="{tag_color}" font-size="10.5" font-weight="600" '
            f'font-family="ui-sans-serif, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif">SOURCE</text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="540" height="172" viewBox="0 0 540 172" role="img" aria-label="{esc(spec.title)} repository card">
  <defs>
    {bg_def}
  </defs>

  <rect x="1" y="1" width="538" height="170" rx="14" fill="{fill_attr}" stroke="{border_color}" stroke-opacity="{border_opacity}" stroke-width="1.3"/>

  <!-- Left Icon Tile (Shot 2 pattern) -->
  <rect x="20" y="20" width="44" height="44" rx="11" fill="{icon_bg}" fill-opacity="{icon_bg_op}" stroke="{spec.accent_from}" stroke-opacity="0.35" stroke-width="1"/>
  <g transform="translate(30, 30)">{_card_icon(spec.icon_kind, stroke=icon_stroke)}</g>

  <!-- Title & Subtitle -->
  <text x="76" y="38" fill="{title_color}" font-size="18" font-weight="700" letter-spacing="-0.3"
        font-family="ui-sans-serif, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif">{esc(spec.title)}</text>
  <text x="76" y="57" fill="{sub_color}" font-size="12" font-weight="600"
        font-family="ui-sans-serif, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif">{esc(spec.subtitle)}</text>

  {live_badge}

  <!-- Description Lines -->
  <text x="20" y="92" fill="{body_color}" font-size="13" font-weight="400"
        font-family="ui-sans-serif, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif">{esc(spec.line1)}</text>
  <text x="20" y="112" fill="{body_color}" font-size="13" font-weight="400"
        font-family="ui-sans-serif, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif">{esc(spec.line2)}</text>

  <!-- Footer -->
  <line x1="20" y1="130" x2="520" y2="130" stroke="#FFFFFF" stroke-opacity="0.10" stroke-width="1"/>
  <circle cx="27" cy="150" r="4.5" fill="{dot_color}"/>
  <text x="38" y="154" fill="{footer_color}" font-size="12" font-weight="600"
        font-family="ui-sans-serif, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif">{esc(spec.lang)}</text>

  <rect x="394" y="138" width="126" height="22" rx="6" fill="{tag_bg}" fill-opacity="{tag_bg_op}"/>
  <text x="457" y="152.5" text-anchor="middle" fill="{tag_color}" font-size="11" font-weight="600"
        font-family="ui-monospace, SFMono-Regular, Menlo, monospace">{esc(spec.tag)}</text>
</svg>
"""


def build_activity_and_stack(data: dict) -> str:
    user = data["data"]["user"]
    repos = user["repositories"]["nodes"]
    cal = user["contributionsCollection"]["contributionCalendar"]
    total_contrib = cal["totalContributions"]
    weeks = cal["weeks"][-46:]  # Fit 46 weeks cleanly inside left panel

    # Map contribution count -> Shot 1 + Shot 2 purple-to-cobalt color ramp
    def cell_color(count: int) -> str:
        if count <= 0:
            return "#242632"
        if count <= 2:
            return "#4C1D95"
        if count <= 5:
            return "#7C3AED"
        if count <= 9:
            return "#6366F1"
        return "#3B82F6"

    cells: list[str] = []
    start_x = 24
    start_y = 64
    step = 14
    size = 10
    for w_idx, week in enumerate(weeks):
        x = start_x + w_idx * step
        for d_idx, day in enumerate(week["contributionDays"]):
            y = start_y + d_idx * step
            c = cell_color(int(day["contributionCount"]))
            cells.append(
                f'<rect x="{x}" y="{y}" width="{size}" height="{size}" rx="2.5" fill="{c}"/>'
            )

    # Compute primary language count across non-fork public repos
    lang_counts: Counter[str] = Counter()
    for r in repos:
        pl = r.get("primaryLanguage")
        lname = pl["name"] if pl else "Docs / Config"
        lang_counts[lname] += 1

    ordered_langs = [
        ("Python", lang_counts.get("Python", 0), "#3572A5"),
        ("TypeScript", lang_counts.get("TypeScript", 0), "#3178C6"),
        ("Jupyter Notebook", lang_counts.get("Jupyter Notebook", 0), "#F59E0B"),
        (
            "JS / HTML / Other",
            sum(
                cnt
                for name, cnt in lang_counts.items()
                if name not in ("Python", "TypeScript", "Jupyter Notebook")
            ),
            "#A855F7",
        ),
    ]
    total_repos = max(1, sum(c for _, c, _ in ordered_langs))

    # Stacked segmented bar + legend rows
    bar_x = 736
    bar_y = 74
    bar_w = 352
    segments: list[str] = []
    cur_x = float(bar_x)
    for idx, (lname, cnt, color) in enumerate(ordered_langs):
        seg_w = (cnt / total_repos) * bar_w
        if idx == len(ordered_langs) - 1:
            seg_w = (bar_x + bar_w) - cur_x
        if seg_w > 0:
            segments.append(
                f'<rect x="{cur_x:.1f}" y="{bar_y}" width="{max(2.0, seg_w):.1f}" height="12" fill="{color}"/>'
            )
            cur_x += seg_w

    legend_rows: list[str] = []
    ly = 114
    for lname, cnt, color in ordered_langs:
        pct = cnt / total_repos * 100.0
        legend_rows.append(
            f'<circle cx="742" cy="{ly - 4}" r="4.5" fill="{color}"/>'
            f'<text x="756" y="{ly}" fill="#E5E7EB" font-size="12.5" font-weight="600" '
            f'font-family="ui-sans-serif, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif">{esc(lname)}</text>'
            f'<text x="1088" y="{ly}" text-anchor="end" fill="#9CA3AF" font-size="12" font-weight="600" '
            f'font-family="ui-monospace, SFMono-Regular, Menlo, monospace">{cnt} repos ({pct:.0f}%)</text>'
        )
        ly += 27

    updated_date = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="226" viewBox="0 0 1120 226" role="img" aria-label="Contribution Activity and Language Distribution">
  <defs>
    <clipPath id="barClip">
      <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="12" rx="6"/>
    </clipPath>
  </defs>

  <!-- Left Panel: Contribution Matrix Tray (Shot 2 + Shot 1) -->
  <rect x="1" y="1" width="690" height="224" rx="16" fill="#16171E" stroke="#282B36" stroke-width="1.2"/>
  <text x="24" y="34" fill="#F9FAFB" font-size="16" font-weight="700"
        font-family="ui-sans-serif, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif">
    {total_contrib} Contributions in the Last Year
  </text>
  <rect x="572" y="18" width="96" height="24" rx="12" fill="#232634"/>
  <text x="620" y="34" text-anchor="middle" fill="#A78BFA" font-size="10.5" font-weight="700"
        font-family="ui-monospace, SFMono-Regular, Menlo, monospace">46W MATRIX</text>

  <!-- Recessed dark heatmap container -->
  <rect x="16" y="50" width="658" height="124" rx="12" fill="#101116" stroke="#20222E" stroke-width="1"/>
  {''.join(cells)}

  <!-- Matrix Legend -->
  <text x="24" y="200" fill="#6B7280" font-size="11" font-family="ui-sans-serif, sans-serif">Synced {updated_date} UTC</text>
  <text x="530" y="200" fill="#6B7280" font-size="11" font-family="ui-sans-serif, sans-serif">Less</text>
  <rect x="560" y="191" width="10" height="10" rx="2.5" fill="#242632"/>
  <rect x="574" y="191" width="10" height="10" rx="2.5" fill="#4C1D95"/>
  <rect x="588" y="191" width="10" height="10" rx="2.5" fill="#7C3AED"/>
  <rect x="602" y="191" width="10" height="10" rx="2.5" fill="#6366F1"/>
  <rect x="616" y="191" width="10" height="10" rx="2.5" fill="#3B82F6"/>
  <text x="634" y="200" fill="#6B7280" font-size="11" font-family="ui-sans-serif, sans-serif">More</text>

  <!-- Right Panel: Original Repos by Primary Language -->
  <rect x="712" y="1" width="407" height="224" rx="16" fill="#16171E" stroke="#282B36" stroke-width="1.2"/>
  <text x="736" y="34" fill="#F9FAFB" font-size="16" font-weight="700"
        font-family="ui-sans-serif, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif">
    Stack Breakdown
  </text>
  <text x="736" y="54" fill="#9CA3AF" font-size="11.5"
        font-family="ui-sans-serif, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif">
    {total_repos} original non-fork repositories
  </text>

  <g clip-path="url(#barClip)">
    {''.join(segments)}
  </g>

  {''.join(legend_rows)}
</svg>
"""


def main() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    cache_env = os.environ.get("GITHUB_DATA_JSON")
    cached = Path(cache_env) if cache_env else None
    data = fetch_github_data(cached)

    user = data["data"]["user"]
    repos = user["repositories"]["nodes"]
    original_repos = int(user["repositories"]["totalCount"])
    total_contrib = int(user["contributionsCollection"]["contributionCalendar"]["totalContributions"])
    live_apps = sum(
        1
        for r in repos
        if r.get("homepageUrl") and "github.com/anushkaaa26" not in r["homepageUrl"]
    )

    (ASSETS_DIR / "hero-banner.svg").write_text(build_hero_banner(live_apps), encoding="utf-8")
    (ASSETS_DIR / "kpi-bento.svg").write_text(
        build_kpi_bento(original_repos, live_apps, total_contrib), encoding="utf-8"
    )
    (ASSETS_DIR / "activity-and-stack.svg").write_text(
        build_activity_and_stack(data), encoding="utf-8"
    )
    for spec in FEATURED_CARDS:
        (ASSETS_DIR / spec.filename).write_text(build_repo_card(spec), encoding="utf-8")

    print(f"Generated {3 + len(FEATURED_CARDS)} dark-UI SVG assets in {ASSETS_DIR}")


if __name__ == "__main__":
    main()
