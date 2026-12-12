#!/usr/bin/env python3
"""
Generate Hägerstrand Space-Time Prism (H2) GitHub Profile SVGs (Dark & Light modes).
Pure Python standard library (zero external dependencies) — safe for daily GitHub Actions.
"""

import json
import os
import urllib.request

USERNAME = os.environ.get("GITHUB_USER", "Charles-delapore")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
ASSETS_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets")
os.makedirs(ASSETS_DIR, exist_ok=True)


def fetch_github_stats(username: str, token: str):
    """Fetch public repo count and annual contributions; fall back gracefully if offline."""
    commits_yr = 501
    public_repos = 19
    if not token:
        return commits_yr, public_repos

    query = """
    query($login: String!) {
      user(login: $login) {
        repositories(privacy: PUBLIC) { totalCount }
        contributionsCollection {
          contributionCalendar { totalContributions }
        }
      }
    }
    """
    payload = json.dumps({"query": query, "variables": {"login": username}}).encode("utf-8")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=payload,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "profile-svg-generator",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            u = data["data"]["user"]
            public_repos = int(u["repositories"]["totalCount"])
            commits_yr = int(u["contributionsCollection"]["contributionCalendar"]["totalContributions"])
    except Exception:
        pass
    return commits_yr, public_repos


THEMES = {
    "dark": {
        "bg1": "#080C18",
        "bg2": "#14102B",
        "panel_bg": "#0F152B",
        "panel_border": "#222C4D",
        "aquarium_base": "#0E1530",
        "aquarium_grid": "#2A3763",
        "aquarium_edge": "#3D4D82",
        "aquarium_top": "#253059",
        "ppa_fill": "#2D2452",
        "ppa_stroke": "#7A6CB0",
        "prism_u1": "#7C6BA8",
        "prism_u2": "#4C3F78",
        "prism_l1": "#3B4D8A",
        "prism_l2": "#1B2852",
        "prism_waist_fill": "#3B2E5A",
        "prism_waist_stroke": "#C4B5FD",
        "prism_edge_u": "#9D8DF1",
        "prism_edge_l": "#6274AD",
        "title": "#EEF3FC",
        "body": "#A6B4D0",
        "body_card": "#9AA8C7",
        "muted": "#7E8CB0",
        "faint": "#647499",
        "violet": "#9D8DF1",
        "violet_hi": "#C4B5FD",
        "blue_hi": "#93C5FD",
        "blue_mid": "#7FA6E8",
        "crimson": "#DC3545",
        "anchor_ring": "#EEF3FC",
        "card_bar_2": "#635599",
        "card_bar_3": "#3B5B9A",
    },
    "light": {
        "bg1": "#F4F6FB",
        "bg2": "#ECEAF6",
        "panel_bg": "#FFFFFF",
        "panel_border": "#CFD8EA",
        "aquarium_base": "#E8EDF7",
        "aquarium_grid": "#C5D0E6",
        "aquarium_edge": "#7A8CB5",
        "aquarium_top": "#BAC6DF",
        "ppa_fill": "#D8D1EE",
        "ppa_stroke": "#6D5B9E",
        "prism_u1": "#7C6BA8",
        "prism_u2": "#5B4B8A",
        "prism_l1": "#4E68A8",
        "prism_l2": "#2E447A",
        "prism_waist_fill": "#6B58A3",
        "prism_waist_stroke": "#433475",
        "prism_edge_u": "#5B4B8A",
        "prism_edge_l": "#3B5491",
        "title": "#0F172A",
        "body": "#334155",
        "body_card": "#475569",
        "muted": "#52607D",
        "faint": "#64748B",
        "violet": "#5B4B8A",
        "violet_hi": "#4C3B82",
        "blue_hi": "#1E4B8F",
        "blue_mid": "#2B569A",
        "crimson": "#C82333",
        "anchor_ring": "#FFFFFF",
        "card_bar_2": "#5B4B8A",
        "card_bar_3": "#2B569A",
    },
}


def iso_pt(u: float, v: float, t: float):
    bx = 552.0 + u * 272.0 + v * 64.0
    by = 326.0 + v * 72.0
    return bx, by - t * 230.0


def build_hero_svg(mode: str, commits_yr: int, public_repos: int) -> str:
    c = THEMES[mode]
    xy_grid = []
    for i in range(6):
        k = i / 5.0
        x1, y1 = iso_pt(k, 0, 0)
        x2, y2 = iso_pt(k, 1, 0)
        xy_grid.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c["aquarium_grid"]}" stroke-width="0.75"/>')
        x3, y3 = iso_pt(0, k, 0)
        x4, y4 = iso_pt(1, k, 0)
        xy_grid.append(f'<line x1="{x3:.1f}" y1="{y3:.1f}" x2="{x4:.1f}" y2="{y4:.1f}" stroke="{c["aquarium_grid"]}" stroke-width="0.75"/>')

    ax0, ay0 = iso_pt(0.34, 0.52, 0.08)
    bx0, by0 = iso_pt(0.64, 0.46, 0.92)
    mx, my = iso_pt(0.49, 0.49, 0.50)
    pr_rx, pr_ry = 98, 28
    ppax, ppay = iso_pt(0.49, 0.49, 0.0)

    traj_u = [0.34, 0.40, 0.54, 0.46, 0.58, 0.64]
    traj_v = [0.52, 0.62, 0.58, 0.38, 0.42, 0.46]
    traj_t = [0.08, 0.24, 0.44, 0.62, 0.78, 0.92]
    traj_pts = [iso_pt(u, v, t) for u, v, t in zip(traj_u, traj_v, traj_t)]
    traj_poly = " ".join(f"{x:.1f},{y:.1f}" for x, y in traj_pts)
    shad_pts = [iso_pt(u, v, 0.0) for u, v in zip(traj_u, traj_v)]
    shad_poly = " ".join(f"{x:.1f},{y:.1f}" for x, y in shad_pts)

    c00 = iso_pt(0, 0, 0); c10 = iso_pt(1, 0, 0); c11 = iso_pt(1, 1, 0); c01 = iso_pt(0, 1, 0)
    t00 = iso_pt(0, 0, 1); t10 = iso_pt(1, 0, 1); t11 = iso_pt(1, 1, 1); t01 = iso_pt(0, 1, 1)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 456" width="960" height="456" role="img" aria-label="Charles-delapore Space-Time Prism Hero">
  <defs>
    <linearGradient id="bg-{mode}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{c['bg1']}"/>
      <stop offset="100%" stop-color="{c['bg2']}"/>
    </linearGradient>
    <linearGradient id="prism-u-{mode}" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{c['prism_u1']}" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="{c['prism_u2']}" stop-opacity="0.44"/>
    </linearGradient>
    <linearGradient id="prism-l-{mode}" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{c['prism_l1']}" stop-opacity="0.42"/>
      <stop offset="100%" stop-color="{c['prism_l2']}" stop-opacity="0.14"/>
    </linearGradient>
  </defs>
  <style>
    .traj-pulse {{
      stroke-dasharray: 280;
      stroke-dashoffset: 0;
      animation: flow-draw 4.5s ease-in-out infinite alternate;
    }}
    .anchor-halo {{
      animation: halo-pulse 3.2s ease-in-out infinite;
    }}
    @keyframes flow-draw {{
      0% {{ stroke-dashoffset: 24; opacity: 0.88; }}
      100% {{ stroke-dashoffset: 0; opacity: 1; }}
    }}
    @keyframes halo-pulse {{
      0%, 100% {{ opacity: 0.25; }}
      50% {{ opacity: 0.72; }}
    }}
  </style>

  <rect width="960" height="456" fill="url(#bg-{mode})"/>
  <rect x="0.5" y="0.5" width="959" height="455" fill="none" stroke="{c['panel_border']}" stroke-width="1"/>

  <polygon points="{c00[0]:.1f},{c00[1]:.1f} {c10[0]:.1f},{c10[1]:.1f} {c11[0]:.1f},{c11[1]:.1f} {c01[0]:.1f},{c01[1]:.1f}" fill="{c['aquarium_base']}" stroke="{c['aquarium_edge']}" stroke-width="1.1"/>
  <g>{''.join(xy_grid)}</g>

  <line x1="{c00[0]:.1f}" y1="{c00[1]:.1f}" x2="{t00[0]:.1f}" y2="{t00[1]:.1f}" stroke="{c['aquarium_grid']}" stroke-width="0.9" stroke-dasharray="4 3"/>
  <line x1="{c10[0]:.1f}" y1="{c10[1]:.1f}" x2="{t10[0]:.1f}" y2="{t10[1]:.1f}" stroke="{c['aquarium_grid']}" stroke-width="0.9" stroke-dasharray="4 3"/>
  <line x1="{c11[0]:.1f}" y1="{c11[1]:.1f}" x2="{t11[0]:.1f}" y2="{t11[1]:.1f}" stroke="{c['aquarium_edge']}" stroke-width="1"/>

  <line x1="{c01[0]:.1f}" y1="{c01[1]:.1f}" x2="{t01[0]:.1f}" y2="{t01[1] - 14:.1f}" stroke="{c['violet']}" stroke-width="1.4"/>
  <polygon points="{t01[0]:.1f},{t01[1] - 20:.1f} {t01[0] - 4:.1f},{t01[1] - 10:.1f} {t01[0] + 4:.1f},{t01[1] - 10:.1f}" fill="{c['violet']}"/>
  <text x="{t01[0] - 10:.1f}" y="{t01[1] - 6:.1f}" text-anchor="end" font-family="'DejaVu Sans Mono', 'SFMono-Regular', Consolas, monospace" font-size="9.5" fill="{c['violet_hi']}" font-weight="700">TIME (T)</text>

  <polygon points="{t00[0]:.1f},{t00[1]:.1f} {t10[0]:.1f},{t10[1]:.1f} {t11[0]:.1f},{t11[1]:.1f} {t01[0]:.1f},{t01[1]:.1f}" fill="none" stroke="{c['aquarium_top']}" stroke-width="0.8" stroke-dasharray="4 4"/>

  <ellipse cx="{ppax:.1f}" cy="{ppay:.1f}" rx="{pr_rx}" ry="{pr_ry}" fill="{c['ppa_fill']}" fill-opacity="0.52" stroke="{c['ppa_stroke']}" stroke-width="1.1" stroke-dasharray="4 3"/>
  <line x1="{mx - pr_rx:.1f}" y1="{my:.1f}" x2="{ppax - pr_rx:.1f}" y2="{ppay:.1f}" stroke="{c['ppa_stroke']}" stroke-width="0.8" stroke-dasharray="3 3" opacity="0.7"/>
  <line x1="{mx + pr_rx:.1f}" y1="{my:.1f}" x2="{ppax + pr_rx:.1f}" y2="{ppay:.1f}" stroke="{c['ppa_stroke']}" stroke-width="0.8" stroke-dasharray="3 3" opacity="0.7"/>
  <polyline points="{shad_poly}" fill="none" stroke="{c['crimson']}" stroke-width="1.2" stroke-dasharray="3 3" opacity="0.65"/>

  <polygon points="{ax0:.1f},{ay0:.1f} {mx - pr_rx:.1f},{my:.1f} {mx + pr_rx:.1f},{my:.1f}" fill="url(#prism-l-{mode})" stroke="{c['prism_edge_l']}" stroke-width="1"/>
  <polygon points="{bx0:.1f},{by0:.1f} {mx - pr_rx:.1f},{my:.1f} {mx + pr_rx:.1f},{my:.1f}" fill="url(#prism-u-{mode})" stroke="{c['prism_edge_u']}" stroke-width="1"/>
  <ellipse cx="{mx:.1f}" cy="{my:.1f}" rx="{pr_rx}" ry="{pr_ry}" fill="{c['prism_waist_fill']}" fill-opacity="0.30" stroke="{c['prism_waist_stroke']}" stroke-width="1.2"/>

  <polyline class="traj-pulse" points="{traj_poly}" fill="none" stroke="{c['crimson']}" stroke-width="2.4"/>
  <circle class="anchor-halo" cx="{ax0:.1f}" cy="{ay0:.1f}" r="10" fill="none" stroke="{c['crimson']}" stroke-width="1"/>
  <circle class="anchor-halo" cx="{bx0:.1f}" cy="{by0:.1f}" r="10" fill="none" stroke="{c['crimson']}" stroke-width="1"/>
  <circle cx="{ax0:.1f}" cy="{ay0:.1f}" r="5" fill="{c['crimson']}" stroke="{c['anchor_ring']}" stroke-width="1.5"/>
  <circle cx="{bx0:.1f}" cy="{by0:.1f}" r="5" fill="{c['crimson']}" stroke="{c['anchor_ring']}" stroke-width="1.5"/>

  <text x="{bx0 + 12:.1f}" y="{by0 + 3:.1f}" font-family="'DejaVu Sans Mono', 'SFMono-Regular', Consolas, monospace" font-size="9.5" font-weight="700" fill="{c['crimson']}">ANCHOR (xⱼ, tⱼ)</text>
  <text x="{ax0 - 12:.1f}" y="{ay0 + 4:.1f}" text-anchor="end" font-family="'DejaVu Sans Mono', 'SFMono-Regular', Consolas, monospace" font-size="9.5" font-weight="700" fill="{c['crimson']}">ANCHOR (xᵢ, tᵢ)</text>
  <text x="{mx + pr_rx + 8:.1f}" y="{my + 3:.1f}" font-family="'DejaVu Sans Mono', 'SFMono-Regular', Consolas, monospace" font-size="8.5" fill="{c['violet_hi']}">STP</text>
  <text x="720" y="426" text-anchor="middle" font-family="'DejaVu Sans Mono', 'SFMono-Regular', Consolas, monospace" font-size="9" fill="{c['muted']}" letter-spacing="1.1">HÄGERSTRAND SPACE-TIME PRISM · POTENTIAL PATH AREA (X, Y, T)</text>

  <rect x="36" y="42" width="46" height="3.5" fill="{c['crimson']}"/>
  <text x="36" y="68" font-family="'DejaVu Sans Mono', 'SFMono-Regular', Consolas, monospace" font-size="10" fill="{c['violet']}" letter-spacing="2">TIME GEOGRAPHY // SPATIOTEMPORAL DATA MINING</text>
  <text x="34" y="132" font-family="'Bebas Neue', 'Inter Display', 'Segoe UI', Helvetica, Arial, sans-serif" font-size="66" font-weight="700" fill="{c['title']}" letter-spacing="2">CHARLES-DELAPORE</text>
  <text x="36" y="162" font-family="'DM Sans', 'Segoe UI', Helvetica, Arial, sans-serif" font-size="14" fill="{c['body']}">Engineering reproducible multi-source spatial pipelines,</text>
  <text x="36" y="184" font-family="'DM Sans', 'Segoe UI', Helvetica, Arial, sans-serif" font-size="14" fill="{c['body']}">engine-level performance benchmarks, and spatiotemporal</text>
  <text x="36" y="206" font-family="'DM Sans', 'Segoe UI', Helvetica, Arial, sans-serif" font-size="14" fill="{c['body']}">causal &amp; anomaly inference across space-time cubes.</text>

  <g transform="translate(36, 250)">
    <rect x="0" y="0" width="416" height="106" fill="{c['panel_bg']}" stroke="{c['panel_border']}" stroke-width="1"/>
    <rect x="0" y="0" width="3" height="106" fill="{c['violet']}"/>
    <text x="16" y="24" font-family="'DejaVu Sans Mono', 'SFMono-Regular', Consolas, monospace" font-size="9.5" fill="{c['violet_hi']}" font-weight="700">SPATIOTEMPORAL ARCHITECTURE</text>
    <text x="16" y="48" font-family="'DejaVu Sans Mono', 'SFMono-Regular', Consolas, monospace" font-size="10.5" fill="{c['title']}">T0  INGEST   ·  STAC / COG / GeoParquet / SQLite</text>
    <text x="16" y="68" font-family="'DejaVu Sans Mono', 'SFMono-Regular', Consolas, monospace" font-size="10.5" fill="{c['title']}">T1  COMPUTE  ·  DuckDB-Spatial / Polars / 38.94×</text>
    <text x="16" y="88" font-family="'DejaVu Sans Mono', 'SFMono-Regular', Consolas, monospace" font-size="10.5" fill="{c['title']}">T2  INFER    ·  Kulldorff Scan / GWR / Granger-FDR</text>
  </g>

  <text x="36" y="426" font-family="'DejaVu Sans Mono', 'SFMono-Regular', Consolas, monospace" font-size="9.5" fill="{c['faint']}">{commits_yr} ANNUAL COMMITS · {public_repos} PUBLIC REPOS · PYTHON 3.12 · POSTGIS</text>
</svg>'''


def build_card_svg(mode: str, bar_color_key: str, tag_color_key: str, tag: str, badge: str, title: str, desc: str, footer: str, footer_color_key: str) -> str:
    c = THEMES[mode]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 460 132" width="460" height="132" role="img" aria-label="{title}">
  <rect width="460" height="132" fill="{c['panel_bg']}"/>
  <rect x="0.5" y="0.5" width="459" height="131" fill="none" stroke="{c['panel_border']}" stroke-width="1"/>
  <rect x="0" y="0" width="3.5" height="132" fill="{c[bar_color_key]}"/>
  <text x="20" y="28" font-family="'DejaVu Sans Mono', 'SFMono-Regular', Consolas, monospace" font-size="10" fill="{c[tag_color_key]}" font-weight="700">{tag}</text>
  <text x="440" y="28" text-anchor="end" font-family="'DejaVu Sans Mono', 'SFMono-Regular', Consolas, monospace" font-size="10" fill="{c['muted']}">{badge}</text>
  <text x="20" y="58" font-family="'DM Sans', 'Segoe UI', Helvetica, Arial, sans-serif" font-size="20" font-weight="700" fill="{c['title']}">{title}</text>
  <text x="20" y="84" font-family="'DM Sans', 'Segoe UI', Helvetica, Arial, sans-serif" font-size="12.5" fill="{c['body_card']}">{desc}</text>
  <text x="20" y="110" font-family="'DejaVu Sans Mono', 'SFMono-Regular', Consolas, monospace" font-size="10.5" fill="{c[footer_color_key]}">{footer}</text>
</svg>'''


def main():
    commits_yr, public_repos = fetch_github_stats(USERNAME, TOKEN)
    cards = [
        (
            "card-01-spatial-join",
            "crimson", "crimson", "01 // ENGINE BENCHMARK", "v0.1.0 · CI",
            "spatial-join-bench",
            "4-engine spatial join (DuckDB, Polars-ST, GeoPandas, SedonaDB)",
            "38.94× adaptive clip()  ·  29–32× 64-vtx subdivision",
            "violet_hi",
        ),
        (
            "card-02-stac-rs",
            "card_bar_2", "violet", "02 // CLOUD-NATIVE EO", "v0.1.0 · CI",
            "stac-rs-pipeline",
            "STAC + COG streaming pipelines for Landsat-8 SUHI &amp; Meta 1m CHM",
            "Rasterio · Xarray · ESA WorldCover · AWS Open Data",
            "blue_hi",
        ),
        (
            "card-03-ming-panel",
            "card_bar_3", "blue_mid", "03 // SPATIOTEMPORAL PANEL", "v0.4.0 · PAGES",
            "ming-famine-jinshi",
            "1° grid × 114-year causal panel (5,736 × 2,841 records)",
            "FDR Granger · GWR · GeoDetector · PySAL",
            "muted",
        ),
        (
            "card-04-sdks-oss",
            "card_bar_3", "blue_mid", "04 // SDKs &amp; OSS MODERNIZATION", "NUMPY 2 · PY 3.12",
            "chgis-client · bruges-ng",
            "Typed geospatial clients (SQLite cache) &amp; modernized OSS forks",
            "PostGIS · GeoParquet · Exact Kulldorff Scan",
            "muted",
        ),
    ]

    for mode in ("dark", "light"):
        hero = build_hero_svg(mode, commits_yr, public_repos)
        with open(os.path.join(ASSETS_DIR, f"hero-h2-{mode}.svg"), "w", encoding="utf-8") as f:
            f.write(hero)
        for slug, bar_k, tag_k, tag, badge, title, desc, foot, foot_k in cards:
            card_svg = build_card_svg(mode, bar_k, tag_k, tag, badge, title, desc, foot, foot_k)
            with open(os.path.join(ASSETS_DIR, f"{slug}-{mode}.svg"), "w", encoding="utf-8") as f:
                f.write(card_svg)

    print(f"Generated H2 SVGs (commits={commits_yr}, repos={public_repos}) in {ASSETS_DIR}")


if __name__ == "__main__":
    main()
