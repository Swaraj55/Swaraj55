"""Draws themed GitHub stats cards (SVG) for the profile README.

Runs inside the "Contribution snake" workflow with the workflow's GITHUB_TOKEN.
Standard library only. Writes into the folder given as the first argument:
  stats.svg      - headline numbers for the last 12 months
  languages.svg  - top languages across my own public repos
  heatmap.svg    - contribution calendar for the last 12 months
  weekdays.svg   - which days of the week I ship on
"""

import datetime as dt
import json
import os
import sys
import urllib.request
from html import escape

BG, PANEL, INK, MUTED, LIME = "#0E1116", "#161B22", "#E6E8EB", "#8B9199", "#B9F23C"
SHADES = ["#1F252D", "#3B4F1A", "#5F8424", "#8DBA2E", LIME]  # 0 contributions -> busiest days
FONT = "font-family:'Segoe UI',Ubuntu,'Helvetica Neue',sans-serif"

QUERY = """
query($login: String!) {
  user(login: $login) {
    followers { totalCount }
    repositories(ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC, first: 100) {
      totalCount
      nodes {
        stargazerCount
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
          edges { size node { name color } }
        }
      }
    }
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      totalPullRequestReviewContributions
      totalIssueContributions
      restrictedContributionsCount
      contributionCalendar {
        totalContributions
        weeks { contributionDays { contributionCount date weekday } }
      }
    }
  }
}
"""


def fetch(login, token):
    body = json.dumps({"query": QUERY, "variables": {"login": login}}).encode()
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=body,
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as res:
        payload = json.load(res)
    if payload.get("errors"):
        raise SystemExit(f"GitHub API error: {payload['errors']}")
    return payload["data"]["user"]


def card(width, height, title, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-label="{escape(title)}">'
        f"<style>text{{{FONT}}}"
        "@keyframes pulse{0%,100%{opacity:1}50%{opacity:.55}}"
        ".p{animation:pulse 2.4s ease-in-out infinite}</style>"
        f'<rect width="{width}" height="{height}" rx="12" fill="{BG}" stroke="#2A3340"/>'
        f'<text x="24" y="36" fill="{LIME}" font-size="17" font-weight="700">{escape(title)}</text>'
        f"{body}</svg>"
    )


def stats_svg(user):
    c = user["contributionsCollection"]
    repos = user["repositories"]
    stars = sum(r["stargazerCount"] for r in repos["nodes"])
    rows = [
        ("Contributions (last 12 months)", c["contributionCalendar"]["totalContributions"]),
        ("Commits", c["totalCommitContributions"]),
        ("Pull requests", c["totalPullRequestContributions"]),
        ("Code reviews", c["totalPullRequestReviewContributions"]),
        ("Private contributions", c["restrictedContributionsCount"]),
        ("Public repos · stars", f'{repos["totalCount"]} · {stars}'),
    ]
    body = ""
    for i, (label, value) in enumerate(rows):
        y = 70 + i * 28
        body += (
            f'<g>'
            f'<circle class="p" cx="30" cy="{y - 5}" r="4" fill="{LIME}"/>'
            f'<text x="44" y="{y}" fill="{INK}" font-size="14">{escape(label)}</text>'
            f'<text x="371" y="{y}" fill="{INK}" font-size="14" font-weight="700" text-anchor="end">{value}</text></g>'
        )
    return card(395, 240, "GitHub stats", body)


def languages_svg(user):
    totals = {}
    for repo in user["repositories"]["nodes"]:
        for edge in repo["languages"]["edges"]:
            name = edge["node"]["name"]
            totals[name] = totals.get(name, 0) + edge["size"]
    top = sorted(totals.items(), key=lambda kv: kv[1], reverse=True)[:6]
    grand = sum(size for _, size in top) or 1
    body, x = "", 24
    for i, (_, size) in enumerate(top):
        w = 347 * size / grand
        opacity = 1 - i * 0.14
        body += f'<rect x="{x:.1f}" y="56" width="{max(w, 2):.1f}" height="10" fill="{LIME}" fill-opacity="{opacity:.2f}"/>'
        x += w
    for i, (name, size) in enumerate(top):
        col, row = i % 2, i // 2
        lx, ly = 24 + col * 180, 100 + row * 30
        body += (
            f'<g>'
            f'<circle cx="{lx + 5}" cy="{ly - 5}" r="5" fill="{LIME}" fill-opacity="{1 - i * 0.14:.2f}"/>'
            f'<text x="{lx + 16}" y="{ly}" fill="{INK}" font-size="13">{escape(name)}</text>'
            f'<text x="{lx + 160}" y="{ly}" fill="{MUTED}" font-size="13" text-anchor="end">{100 * size / grand:.1f}%</text></g>'
        )
    if not top:
        body = f'<text x="24" y="80" fill="{MUTED}" font-size="13">No public code yet</text>'
    return card(395, 240, "Top languages (public repos)", body)


def shade(count, peak):
    if count == 0:
        return SHADES[0]
    return SHADES[min(4, 1 + int(3 * count / max(peak, 1)))]


def heatmap_svg(user):
    weeks = user["contributionsCollection"]["contributionCalendar"]["weeks"]
    days = [d for w in weeks for d in w["contributionDays"]]
    peak = max((d["contributionCount"] for d in days), default=0)
    size, gap, left, top = 12, 3, 40, 62
    body = ""
    for wi, week in enumerate(weeks):
        for d in week["contributionDays"]:
            x, y = left + wi * (size + gap), top + d["weekday"] * (size + gap)
            tip = f'{d["contributionCount"]} contributions on {d["date"]}'
            body += (
                f'<rect x="{x}" y="{y}" width="{size}" height="{size}" rx="2" '
                f'fill="{shade(d["contributionCount"], peak)}"><title>{tip}</title></rect>'
            )
    for label, row in (("Mon", 1), ("Wed", 3), ("Fri", 5)):
        body += f'<text x="8" y="{top + row * (size + gap) + 10}" fill="{MUTED}" font-size="11">{label}</text>'
    last_month = None
    for wi, week in enumerate(weeks):
        month = dt.date.fromisoformat(week["contributionDays"][0]["date"]).strftime("%b")
        if month != last_month:
            body += f'<text x="{left + wi * (size + gap)}" y="54" fill="{MUTED}" font-size="11">{month}</text>'
            last_month = month
    width = left + len(weeks) * (size + gap) + 20
    ly = top + 7 * (size + gap) + 18
    body += f'<text x="{width - 186}" y="{ly + 10}" fill="{MUTED}" font-size="11">Less</text>'
    for i, colour in enumerate(SHADES):
        body += f'<rect x="{width - 156 + i * 16}" y="{ly}" width="12" height="12" rx="2" fill="{colour}"/>'
    body += f'<text x="{width - 72}" y="{ly + 10}" fill="{MUTED}" font-size="11">More</text>'
    return card(width, ly + 30, "Contribution calendar (last 12 months)", body)


def weekdays_svg(user):
    weeks = user["contributionsCollection"]["contributionCalendar"]["weeks"]
    totals = [0] * 7
    for week in weeks:
        for d in week["contributionDays"]:
            totals[d["weekday"]] += d["contributionCount"]
    names = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
    peak = max(totals) or 1
    body = ""
    for i, total in enumerate(totals):
        h = 120 * total / peak
        x, base = 34 + i * 48, 190
        fill = LIME if total == peak else "#5F8424"
        body += (
            f'<g>'
            f'<rect x="{x}" y="{base - h:.1f}" width="30" height="{max(h, 2):.1f}" rx="4" fill="{fill}">'
            f"<title>{total} contributions on {names[i]}days</title></rect>"
            f'<text x="{x + 15}" y="{base + 18}" fill="{MUTED}" font-size="12" text-anchor="middle">{names[i]}</text></g>'
        )
    return card(395, 225, "When I ship (by weekday)", body)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "dist"
    os.makedirs(out, exist_ok=True)
    user = fetch(os.environ["GITHUB_LOGIN"], os.environ["GITHUB_TOKEN"])
    files = {
        "stats.svg": stats_svg(user),
        "languages.svg": languages_svg(user),
        "heatmap.svg": heatmap_svg(user),
        "weekdays.svg": weekdays_svg(user),
    }
    for name, svg in files.items():
        with open(os.path.join(out, name), "w", encoding="utf-8") as fh:
            fh.write(svg)
    print("wrote", ", ".join(files))


if __name__ == "__main__":
    main()
