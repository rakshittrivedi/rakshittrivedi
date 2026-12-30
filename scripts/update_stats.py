#!/usr/bin/env python3
"""Self-hosted GitHub analytics generator for RAKSHIT.exe.

Uses only Python stdlib so it runs anywhere (locally or in GitHub Actions)
with zero pip installs required.

Generates:
  - assets/stats-card.svg
  - assets/langs-card.svg
  - assets/github-snake-dark.svg
And updates the <!-- LAST_SYNC --> marker in README.md.
"""
from __future__ import annotations

import datetime as dt
import html
import json
import os
import re
import urllib.error
import urllib.request
from pathlib import Path

USERNAME = os.environ.get("GITHUB_USERNAME", "rakshittrivedi")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)

LANG_COLORS = {
    "TypeScript": "#38BDF8",
    "Python": "#52E0D0",
    "Jupyter Notebook": "#26A69A",
    "JavaScript": "#E6C767",
    "CSS": "#64B5F6",
    "HTML": "#E07A5F",
    "C++": "#8FAADC",
    "C": "#9EB3C2",
    "Java": "#D49B6A",
    "Dockerfile": "#4FB3BF",
}

HEAT_COLORS = [
    "#0D1922",  # level 0 (empty)
    "#0E3942",  # level 1
    "#135D66",  # level 2
    "#00A896",  # level 3
    "#52E0D0",  # level 4
]


def fetch_json(url: str) -> dict | list:
    headers = {
        "User-Agent": "RAKSHIT-exe-stats-updater",
        "Accept": "application/vnd.github+json",
    }
    if TOKEN and "api.github.com" in url:
        headers["Authorization"] = f"Bearer {TOKEN}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def compute_streaks(days: list[dict]) -> tuple[int, int, int]:
    """Return (longest_streak, current_streak, active_days) from daily contribution list."""
    longest = 0
    run = 0
    active = 0
    for d in days:
        cnt = int(d.get("count", 0))
        if cnt > 0:
            active += 1
            run += 1
            if run > longest:
                longest = run
        else:
            run = 0

    # Current streak: allow today (last entry) to be 0 if yesterday had activity
    current = 0
    idx = len(days) - 1
    if idx >= 0 and int(days[idx].get("count", 0)) == 0:
        idx -= 1
    while idx >= 0 and int(days[idx].get("count", 0)) > 0:
        current += 1
        idx -= 1

    return longest, current, active


def render_stats_card(
    public_repos: int,
    own_repos: int,
    stars: int,
    followers: int,
    contribs_year: int,
    longest_streak: int,
    current_streak: int,
    active_days: int,
    joined_year: str,
) -> str:
    metrics = [
        ("CONTRIBUTIONS (1Y)", str(contribs_year), "#52E0D0"),
        ("PUBLIC REPOS", f"{public_repos} ({own_repos} own)", "#F0F6FC"),
        ("STARS EARNED", str(stars), "#F0F6FC"),
        ("ACTIVE DAYS (1Y)", str(active_days), "#52E0D0"),
        ("LONGEST STREAK", f"{longest_streak} days", "#F0F6FC"),
        ("CURRENT STREAK", f"{current_streak} days", "#52E0D0" if current_streak > 0 else "#9EB3C2"),
    ]
    cells = []
    for i, (label, val, col) in enumerate(metrics):
        col_i = i % 3
        row_i = i // 3
        x = 26 + col_i * 176
        y = 58 + row_i * 64
        cells.append(
            f'<rect x="{x}" y="{y}" width="164" height="52" rx="6" fill="#0B1922" stroke="#18424B" stroke-width="1"/>'
            f'<text x="{x + 12}" y="{y + 20}" font-family="\'Consolas\',\'Courier New\',monospace" font-size="9.5" fill="#7DA0AE" letter-spacing="0.8">{html.escape(label)}</text>'
            f'<text x="{x + 12}" y="{y + 40}" font-family="\'Segoe UI\',\'Arial\',sans-serif" font-size="16" font-weight="700" fill="{col}">{html.escape(val)}</text>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="568" height="202" viewBox="0 0 568 202">
  <defs>
    <linearGradient id="sbg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#091017"/>
      <stop offset="100%" stop-color="#0B1922"/>
    </linearGradient>
    <linearGradient id="stop" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#52E0D0" stop-opacity="0.9"/>
      <stop offset="100%" stop-color="#00BFA6" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="566" height="200" rx="10" fill="url(#sbg)" stroke="#1B4650" stroke-width="1.4"/>
  <line x1="20" y1="2" x2="520" y2="2" stroke="url(#stop)" stroke-width="2"/>
  <circle cx="30" cy="30" r="3.5" fill="#52E0D0">
    <animate attributeName="opacity" values="1;0.35;1" dur="2.4s" repeatCount="indefinite"/>
  </circle>
  <text x="44" y="34" font-family="\'Consolas\',\'Courier New\',monospace" font-size="12" font-weight="700" fill="#52E0D0" letter-spacing="1.4">GITHUB TELEMETRY // @{html.escape(USERNAME)}</text>
  <text x="542" y="34" text-anchor="end" font-family="\'Consolas\',\'Courier New\',monospace" font-size="10" fill="#6F909E">SINCE {html.escape(joined_year)} · {followers} FOLLOWERS</text>
  {''.join(cells)}
  <text x="26" y="188" font-family="\'Consolas\',\'Courier New\',monospace" font-size="9.5" fill="#5C7F8A">SELF-HOSTED · ZERO THIRD-PARTY UPTIME DEPENDENCY</text>
</svg>'''


def render_langs_card(lang_bytes: dict[str, int]) -> str:
    # Filter tiny build/batch noise from display if > 5 languages
    items = sorted(lang_bytes.items(), key=lambda kv: -kv[1])
    total = sum(v for _, v in items) or 1
    top = items[:6]
    top_total = sum(v for _, v in top) or 1

    # Stacked progress bar
    bar_x, bar_y, bar_w, bar_h = 26, 56, 516, 12
    segs = []
    cx = float(bar_x)
    for i, (lang, val) in enumerate(top):
        w = bar_w * (val / top_total)
        col = LANG_COLORS.get(lang, "#52E0D0")
        if i == len(top) - 1:
            w = (bar_x + bar_w) - cx
        segs.append(f'<rect x="{cx:.1f}" y="{bar_y}" width="{max(2.0, w):.1f}" height="{bar_h}" fill="{col}"/>')
        cx += w

    legend = []
    for i, (lang, val) in enumerate(top):
        pct = (val / total) * 100.0
        col = LANG_COLORS.get(lang, "#52E0D0")
        col_i = i % 2
        row_i = i // 2
        lx = 26 + col_i * 264
        ly = 88 + row_i * 28
        bar_sub_w = int(round(110 * (val / top[0][1])))
        legend.append(
            f'<circle cx="{lx + 5}" cy="{ly + 5}" r="4" fill="{col}"/>'
            f'<text x="{lx + 16}" y="{ly + 9}" font-family="\'Consolas\',\'Courier New\',monospace" font-size="11" fill="#DCE8EE">{html.escape(lang)}</text>'
            f'<rect x="{lx + 128}" y="{ly + 2}" width="110" height="6" rx="3" fill="#0F2630"/>'
            f'<rect x="{lx + 128}" y="{ly + 2}" width="{max(3, bar_sub_w)}" height="6" rx="3" fill="{col}" opacity="0.88"/>'
            f'<text x="{lx + 248}" y="{ly + 9}" text-anchor="end" font-family="\'Consolas\',\'Courier New\',monospace" font-size="10.2" fill="#8FB0BC">{pct:.1f}%</text>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="568" height="202" viewBox="0 0 568 202">
  <defs>
    <linearGradient id="lbg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#091017"/>
      <stop offset="100%" stop-color="#0B1922"/>
    </linearGradient>
    <clipPath id="barClip">
      <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="6"/>
    </clipPath>
    <linearGradient id="ltop" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#52E0D0" stop-opacity="0.9"/>
      <stop offset="100%" stop-color="#00BFA6" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="566" height="200" rx="10" fill="url(#lbg)" stroke="#1B4650" stroke-width="1.4"/>
  <line x1="20" y1="2" x2="520" y2="2" stroke="url(#ltop)" stroke-width="2"/>
  <text x="26" y="34" font-family="\'Consolas\',\'Courier New\',monospace" font-size="12" font-weight="700" fill="#52E0D0" letter-spacing="1.4">LANGUAGE DISTRIBUTION</text>
  <text x="542" y="34" text-anchor="end" font-family="\'Consolas\',\'Courier New\',monospace" font-size="10" fill="#6F909E">BY CODE BYTES (NON-FORK)</text>
  <g clip-path="url(#barClip)">{''.join(segs)}</g>
  {''.join(legend)}
  <text x="26" y="188" font-family="\'Consolas\',\'Courier New\',monospace" font-size="9.5" fill="#5C7F8A">UPDATED AUTOMATICALLY VIA GITHUB ACTIONS</text>
</svg>'''


def render_contribution_snake(days: list[dict], total_year: int) -> str:
    """Render an animated teal Contribution Snake over the real 53x7 GitHub grid."""
    cell = 14
    gap = 4
    step = cell + gap
    rows = 7
    # Build columns (weeks) aligned Sunday=0..Saturday=6
    grid_days = days[-371:]  # up to 53 full weeks
    cols = (len(grid_days) + 6) // 7
    pad_x, pad_y = 28, 48
    W = pad_x * 2 + cols * step - gap
    H = pad_y + rows * step + 46

    rects = []
    # Map (col, row) -> center (cx, cy) for snake path
    path_pts = []
    for idx, d in enumerate(grid_days):
        c = idx // 7
        r = idx % 7
        lvl = min(4, max(0, int(d.get("level", 0))))
        x = pad_x + c * step
        y = pad_y + r * step
        color = HEAT_COLORS[lvl]
        rects.append(
            f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3" fill="{color}" stroke="#122732" stroke-width="0.6">'
            f'<title>{html.escape(d.get("date", ""))}: {int(d.get("count", 0))} contributions</title>'
            f'</rect>'
        )

    # Serpentine path across the entire contribution grid
    for c in range(cols):
        r_iter = range(rows) if c % 2 == 0 else range(rows - 1, -1, -1)
        for r in r_iter:
            if c * 7 + r < len(grid_days):
                cx = pad_x + c * step + cell / 2
                cy = pad_y + r * step + cell / 2
                path_pts.append(f"{cx:.1f},{cy:.1f}")

    # Build smooth SVG path string for animateMotion
    if path_pts:
        d_path = "M " + " L ".join(path_pts)
    else:
        d_path = f"M {pad_x},{pad_y}"

    # Multi-segment animated teal snake (head + 5 glowing trailing segments)
    dur_s = 32
    snake_segs = []
    seg_specs = [
        (6.4, "#A8FAF0", 1.0, 0.0),
        (5.6, "#52E0D0", 0.92, 0.14),
        (4.8, "#00D4C0", 0.80, 0.28),
        (4.0, "#00A896", 0.66, 0.42),
        (3.2, "#136F78", 0.50, 0.56),
        (2.4, "#0E4A52", 0.35, 0.70),
    ]
    for radius, col, opacity, delay in seg_specs:
        snake_segs.append(
            f'<circle r="{radius}" fill="{col}" opacity="{opacity}">'
            f'<animateMotion dur="{dur_s}s" begin="-{delay:.2f}s" repeatCount="indefinite" path="{d_path}"/>'
            f'</circle>'
        )

    # Subtle glowing radar trail along path using stroke-dasharray
    trail_svg = (
        f'<path d="{d_path}" fill="none" stroke="#52E0D0" stroke-width="2.2" '
        f'stroke-linecap="round" stroke-linejoin="round" opacity="0.16"/>'
    )

    # Legend squares bottom-right
    leg_x = W - pad_x - 148
    leg_y = H - 28
    legend = [
        f'<text x="{leg_x - 8}" y="{leg_y + 10}" text-anchor="end" font-family="\'Consolas\',\'Courier New\',monospace" font-size="9.5" fill="#6F909E">Less</text>'
    ]
    for i, hc in enumerate(HEAT_COLORS):
        legend.append(f'<rect x="{leg_x + i * 16}" y="{leg_y}" width="11" height="11" rx="2.5" fill="{hc}" stroke="#183842" stroke-width="0.6"/>')
    legend.append(
        f'<text x="{leg_x + 84}" y="{leg_y + 10}" font-family="\'Consolas\',\'Courier New\',monospace" font-size="9.5" fill="#6F909E">More</text>'
    )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  <defs>
    <linearGradient id="gbg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#070C12"/>
      <stop offset="100%" stop-color="#0A1620"/>
    </linearGradient>
    <linearGradient id="gtop" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#52E0D0" stop-opacity="0"/>
      <stop offset="50%" stop-color="#52E0D0" stop-opacity="0.9"/>
      <stop offset="100%" stop-color="#52E0D0" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="10" fill="url(#gbg)" stroke="#1B4650" stroke-width="1.4"/>
  <line x1="60" y1="2" x2="{W - 60}" y2="2" stroke="url(#gtop)" stroke-width="2"/>
  <circle cx="{pad_x + 4}" cy="24" r="3.5" fill="#52E0D0">
    <animate attributeName="opacity" values="1;0.3;1" dur="2.2s" repeatCount="indefinite"/>
  </circle>
  <text x="{pad_x + 16}" y="28" font-family="\'Consolas\',\'Courier New\',monospace" font-size="11.5" font-weight="700" fill="#52E0D0" letter-spacing="1.4">CONTRIBUTION GRID // {total_year} CONTRIBUTIONS (LAST 12M)</text>
  <text x="{W - pad_x}" y="28" text-anchor="end" font-family="\'Consolas\',\'Courier New\',monospace" font-size="10" fill="#6F909E">ANIMATED SNAKE · LIVE DATA</text>
  {''.join(rects)}
  {trail_svg}
  {''.join(snake_segs)}
  <text x="{pad_x}" y="{H - 18}" font-family="\'Consolas\',\'Courier New\',monospace" font-size="9.5" fill="#5C7F8A">@{html.escape(USERNAME)} · AUTO-SYNCED VIA GITHUB ACTIONS</text>
  {''.join(legend)}
</svg>'''


def to_light_svg(svg: str, is_snake: bool = False) -> str:
    """Convert a dark obsidian+teal SVG cleanly into a crisp light-mode variant."""
    swaps = [
        ("#070C12", "#F4F8FA"),
        ("#0A1620", "#FFFFFF"),
        ("#091017", "#F4F8FA"),
        ("#0B1922", "#FFFFFF"),
        ("#0F2630", "#DCE9EE"),
        ("#1B4650", "#8BB8C0"),
        ("#18424B", "#B0CFD6"),
        ("#122732", "#CBE0E6"),
        ("#183842", "#B0CFD6"),
        ("#F0F6FC", "#0C1C26"),
        ("#DCE8EE", "#16303D"),
        ("#8FB0BC", "#456876"),
        ("#7DA0AE", "#4A6D7B"),
        ("#6F909E", "#5A7885"),
        ("#5C7F8A", "#648390"),
        ("#9EB3C2", "#4E6A78"),
        ("#52E0D0", "#00897B"),
        ("#00BFA6", "#00897B"),
        ("#00D4C0", "#009688"),
        ("#A8FAF0", "#00695C"),
    ]
    out = svg
    for a, b in swaps:
        out = out.replace(a, b)
    if is_snake:
        out = out.replace("#0D1922", "#E6EEF1")
        out = out.replace("#0E3942", "#B2DFDB")
        out = out.replace("#135D66", "#4DB6AC")
        out = out.replace("#00A896", "#00897B")
    return out


def update_readme_timestamp(readme_path: Path, stamp: str) -> None:
    if not readme_path.exists():
        return
    txt = readme_path.read_text(encoding="utf-8")
    pattern = re.compile(r"<!-- LAST_SYNC:START -->.*?<!-- LAST_SYNC:END -->", re.DOTALL)
    replacement = f"<!-- LAST_SYNC:START -->`LAST_SYNC: {stamp} UTC`<!-- LAST_SYNC:END -->"
    if pattern.search(txt):
        new_txt = pattern.sub(replacement, txt)
        if new_txt != txt:
            readme_path.write_text(new_txt, encoding="utf-8")


def main() -> None:
    user = fetch_json(f"https://api.github.com/users/{USERNAME}")
    repos = fetch_json(f"https://api.github.com/users/{USERNAME}/repos?per_page=100")

    public_repos = int(user.get("public_repos", 0))
    followers = int(user.get("followers", 0))
    joined_year = str(user.get("created_at", "2025"))[:4]

    own_repos = [r for r in repos if isinstance(r, dict) and not r.get("fork")]
    stars = sum(int(r.get("stargazers_count", 0)) for r in own_repos)

    lang_bytes: dict[str, int] = {}
    for r in own_repos:
        try:
            lb = fetch_json(r["languages_url"])
            if isinstance(lb, dict):
                for k, v in lb.items():
                    lang_bytes[k] = lang_bytes.get(k, 0) + int(v)
        except Exception:
            pass

    contrib_data = fetch_json(f"https://github-contributions-api.jogruber.de/v4/{USERNAME}?y=last")
    days = contrib_data.get("contributions", []) if isinstance(contrib_data, dict) else []
    total_year = int(contrib_data.get("total", {}).get("lastYear", sum(int(d.get("count", 0)) for d in days)))
    longest_streak, current_streak, active_days = compute_streaks(days)

    stats_svg = render_stats_card(
        public_repos=public_repos,
        own_repos=len(own_repos),
        stars=stars,
        followers=followers,
        contribs_year=total_year,
        longest_streak=longest_streak,
        current_streak=current_streak,
        active_days=active_days,
        joined_year=joined_year,
    )
    langs_svg = render_langs_card(lang_bytes)
    snake_svg = render_contribution_snake(days, total_year)

    (ASSETS / "stats-card.svg").write_text(stats_svg, encoding="utf-8")
    (ASSETS / "langs-card.svg").write_text(langs_svg, encoding="utf-8")
    (ASSETS / "github-snake-dark.svg").write_text(snake_svg, encoding="utf-8")

    # Generate light-mode counterparts via deterministic palette mapping
    (ASSETS / "stats-card-light.svg").write_text(to_light_svg(stats_svg), encoding="utf-8")
    (ASSETS / "langs-card-light.svg").write_text(to_light_svg(langs_svg), encoding="utf-8")
    (ASSETS / "github-snake-light.svg").write_text(to_light_svg(snake_svg, is_snake=True), encoding="utf-8")

    stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M")
    update_readme_timestamp(ROOT / "README.md", stamp)

    print(
        f"Updated stats ({total_year} contribs, "
        f"{public_repos} repos, {stars} stars, streak {current_streak}/{longest_streak}) "
        f"at {stamp} UTC"
    )


if __name__ == "__main__":
    main()
