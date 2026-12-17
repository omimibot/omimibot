#!/usr/bin/env python3
"""Generate GitHub profile stats/language SVG cards and refresh README activity."""

from __future__ import annotations

import datetime as dt
import html
import json
import math
import os
import re
import urllib.error
import urllib.request
from pathlib import Path

USERNAME = os.environ.get("GITHUB_PROFILE_USER", "omimibot")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
ROOT = Path(__file__).resolve().parent.parent
README_PATH = ROOT / "README.md"
ASSETS_DIR = ROOT / "assets"

GRAPHQL_QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      totalIssueContributions
      totalPullRequestReviewContributions
      contributionCalendar {
        totalContributions
      }
    }
    repositoriesContributedTo(contributionTypes: [COMMIT, ISSUE, PULL_REQUEST, REPOSITORY]) {
      totalCount
    }
    pullRequests { totalCount }
    issues { totalCount }
    followers { totalCount }
    repositories(first: 100, ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC) {
      nodes {
        name
        stargazerCount
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
          edges {
            size
            node { name color }
          }
        }
      }
    }
  }
}
"""

THEMES = {
    "dark": {
        "bg": "#0d1117",
        "border": "#30363d",
        "title": "#58a6ff",
        "text": "#c9d1d9",
        "muted": "#8b949e",
        "icon": "#58a6ff",
        "ring_bg": "#21262d",
        "ring_fg": "#58a6ff",
        "bar_bg": "#21262d",
    },
    "light": {
        "bg": "#ffffff",
        "border": "#d0d7de",
        "title": "#0969da",
        "text": "#1f2328",
        "muted": "#656d76",
        "icon": "#0969da",
        "ring_bg": "#eaeef2",
        "ring_fg": "#0969da",
        "bar_bg": "#eaeef2",
    },
}


def api_get(url: str) -> object:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": f"{USERNAME}-profile-readme",
    }
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def api_graphql(query: str, variables: dict[str, object]) -> dict:
    headers = {
        "Accept": "application/vnd.github+json",
        "Content-Type": "application/json",
        "User-Agent": f"{USERNAME}-profile-readme",
    }
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query, "variables": variables}).encode("utf-8"),
        headers=headers,
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def replace_block(text: str, name: str, body: str) -> str:
    pattern = re.compile(rf"(<!-- {name}:START -->).*?(<!-- {name}:END -->)", re.DOTALL)
    updated, count = pattern.subn(f"\\1\n{body.strip()}\n\\2", text, count=1)
    if count != 1:
        raise RuntimeError(f"Missing marker pair for {name}")
    return updated


def calculate_rank(
    *,
    commits: int,
    prs: int,
    issues: int,
    reviews: int,
    stars: int,
    followers: int,
) -> tuple[str, float]:
    """Standard GitHub stats percentile & letter grade (S, A+, A, A-, B+, B, B-, C+, C)."""
    def exp_cdf(x: float) -> float:
        return 1.0 - math.pow(2.0, -x)

    def log_normal_cdf(x: float) -> float:
        return x / (1.0 + x)

    total_weight = 2.0 + 3.0 + 1.0 + 1.0 + 4.0 + 1.0
    score = (
        2.0 * exp_cdf(commits / 250.0)
        + 3.0 * exp_cdf(prs / 50.0)
        + 1.0 * exp_cdf(issues / 25.0)
        + 1.0 * exp_cdf(reviews / 2.0)
        + 4.0 * log_normal_cdf(stars / 50.0)
        + 1.0 * log_normal_cdf(followers / 10.0)
    )
    percentile = 100.0 * (1.0 - score / total_weight)
    thresholds = [
        (1.0, "S"),
        (12.5, "A+"),
        (25.0, "A"),
        (37.5, "A-"),
        (50.0, "B+"),
        (62.5, "B"),
        (75.0, "B-"),
        (87.5, "C+"),
        (100.0, "C"),
    ]
    level = "C"
    for limit, grade in thresholds:
        if percentile <= limit:
            level = grade
            break
    # Progress fill fraction (higher score -> fuller ring, min 12% so ring is clearly visible)
    progress = max(0.12, min(0.98, 1.0 - percentile / 100.0))
    return level, progress


def fmt_num(n: int) -> str:
    if n >= 1_000_000:
        return f"{n / 1_000_000:.1f}M"
    if n >= 1_000:
        return f"{n / 1_000:.1f}k"
    return str(n)


def render_stats_svg(stats: dict[str, int], grade: str, progress: float, theme: dict[str, str]) -> str:
    r = 40.0
    circ = 2.0 * math.pi * r
    dash_offset = circ * (1.0 - progress)
    title = html.escape(f"{USERNAME}'s GitHub Stats")
    rows = [
        (
            "Total Stars Earned:",
            fmt_num(stats["stars"]),
            "M8 .25a.75.75 0 0 1 .673.418l1.882 3.815 4.21.612a.75.75 0 0 1 .416 1.279l-3.046 2.97.719 4.192a.751.751 0 0 1-1.088.791L8 12.347l-3.766 1.98a.75.75 0 0 1-1.088-.79l.72-4.194L.818 6.374a.75.75 0 0 1 .416-1.28l4.21-.611L7.327.668A.75.75 0 0 1 8 .25Z",
        ),
        (
            "Total Commits:",
            fmt_num(stats["commits"]),
            "M1.643 3.143.427 1.927A.25.25 0 0 0 0 2.104V5.75c0 .138.112.25.25.25h3.646a.25.25 0 0 0 .177-.427L2.715 4.215a6.5 6.5 0 1 1-1.18 4.458.75.75 0 1 0-1.493.154 8.001 8.001 0 1 0 1.6-5.684ZM7.75 4a.75.75 0 0 1 .75.75v2.992l2.028.812a.75.75 0 0 1-.557 1.392l-2.5-1A.751.751 0 0 1 7 8.25v-3.5A.75.75 0 0 1 7.75 4Z",
        ),
        (
            "Total PRs:",
            fmt_num(stats["prs"]),
            "M1.5 3.25a2.25 2.25 0 1 1 3 2.122v5.256a2.251 2.251 0 1 1-1.5 0V5.372A2.25 2.25 0 0 1 1.5 3.25Zm5.677-.177L9.573.677A.25.25 0 0 1 10 .854V2.5h1A2.5 2.5 0 0 1 13.5 5v5.628a2.251 2.251 0 1 1-1.5 0V5a1 1 0 0 0-1-1h-1v1.646a.25.25 0 0 1-.427.177L7.177 3.427a.25.25 0 0 1 0-.354Z",
        ),
        (
            "Total Issues:",
            fmt_num(stats["issues"]),
            "M8 9.5a1.5 1.5 0 1 0 0-3 1.5 1.5 0 0 0 0 3ZM8 0a8 8 0 1 1 0 16A8 8 0 0 1 8 0ZM1.5 8a6.5 6.5 0 1 0 13 0 6.5 6.5 0 0 0-13 0Z",
        ),
        (
            "Contributed to:",
            fmt_num(stats["contributed_to"]),
            "M2 2.5A2.5 2.5 0 0 1 4.5 0h8.75a.75.75 0 0 1 .75.75v12.5a.75.75 0 0 1-.75.75h-2.5a.75.75 0 0 1 0-1.5h1.75v-2h-8a1 1 0 0 0-.714 1.7.75.75 0 1 1-1.072 1.05A2.495 2.495 0 0 1 2 11.5Zm10.5-1h-8a1 1 0 0 0-1 1v6.708A2.486 2.486 0 0 1 4.5 9h8Z",
        ),
    ]

    row_svg = []
    for idx, (label, val, icon_path) in enumerate(rows):
        y = 58 + idx * 26
        row_svg.append(
            f'<g transform="translate(24, {y})">'
            f'<svg width="16" height="16" viewBox="0 0 16 16" y="-12" fill="{theme["icon"]}">'
            f'<path d="{icon_path}"/></svg>'
            f'<text x="25" y="0" class="stat-label">{html.escape(label)}</text>'
            f'<text x="200" y="0" class="stat-value" text-anchor="end">{html.escape(val)}</text>'
            f"</g>"
        )

    return f"""<svg width="460" height="195" viewBox="0 0 460 195" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{title}">
  <style>
    .title {{ font: 600 18px 'Segoe UI', Ubuntu, -apple-system, BlinkMacSystemFont, sans-serif; fill: {theme["title"]}; }}
    .stat-label {{ font: 600 13.5px 'Segoe UI', Ubuntu, -apple-system, BlinkMacSystemFont, sans-serif; fill: {theme["text"]}; }}
    .stat-value {{ font: 700 13.5px 'Segoe UI', Ubuntu, -apple-system, BlinkMacSystemFont, sans-serif; fill: {theme["text"]}; }}
    .rank-text {{ font: 800 26px 'Segoe UI', Ubuntu, -apple-system, BlinkMacSystemFont, sans-serif; fill: {theme["text"]}; }}
    .rank-sub {{ font: 500 11px 'Segoe UI', Ubuntu, -apple-system, BlinkMacSystemFont, sans-serif; fill: {theme["muted"]}; }}
  </style>
  <rect x="0.5" y="0.5" width="459" height="194" rx="8" fill="{theme["bg"]}" stroke="{theme["border"]}"/>
  <text x="24" y="34" class="title">{title}</text>
  {"".join(row_svg)}
  <g transform="translate(362, 102)">
    <circle cx="0" cy="0" r="{r:.0f}" stroke="{theme["ring_bg"]}" stroke-width="6.5" fill="none"/>
    <circle cx="0" cy="0" r="{r:.0f}" stroke="{theme["ring_fg"]}" stroke-width="6.5" fill="none"
            stroke-linecap="round" stroke-dasharray="{circ:.2f}" stroke-dashoffset="{dash_offset:.2f}"
            transform="rotate(-90)"/>
    <text x="0" y="8" text-anchor="middle" class="rank-text">{html.escape(grade)}</text>
    <text x="0" y="62" text-anchor="middle" class="rank-sub">{fmt_num(stats["contributions"])} contributions</text>
  </g>
</svg>
"""


def render_langs_svg(langs: list[tuple[str, str, int]], theme: dict[str, str]) -> str:
    total = sum(size for _, _, size in langs) or 1
    top = langs[:6]
    bar_w = 412.0
    bar_parts = []
    cursor = 0.0
    for idx, (name, color, size) in enumerate(top):
        w = bar_w - cursor if idx == len(top) - 1 else bar_w * (size / total)
        if w > 0:
            bar_parts.append(
                f'<rect x="{cursor:.2f}" y="0" width="{w:.2f}" height="10" fill="{html.escape(color)}"/>'
            )
            cursor += w

    legend_parts = []
    for idx, (name, color, size) in enumerate(top):
        col = idx % 2
        row = idx // 2
        x = 24 + col * 210
        y = 104 + row * 28
        pct = 100.0 * size / total
        legend_parts.append(
            f'<g transform="translate({x}, {y})">'
            f'<circle cx="5" cy="-4.5" r="5" fill="{html.escape(color)}"/>'
            f'<text x="16" y="0" class="lang-name">{html.escape(name)}</text>'
            f'<text x="188" y="0" class="lang-pct" text-anchor="end">{pct:.1f}%</text>'
            f"</g>"
        )

    now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d UTC")
    return f"""<svg width="460" height="195" viewBox="0 0 460 195" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Most Used Languages">
  <defs>
    <clipPath id="lang-bar-clip">
      <rect x="0" y="0" width="{bar_w:.0f}" height="10" rx="5"/>
    </clipPath>
  </defs>
  <style>
    .title {{ font: 600 18px 'Segoe UI', Ubuntu, -apple-system, BlinkMacSystemFont, sans-serif; fill: {theme["title"]}; }}
    .lang-name {{ font: 600 13.5px 'Segoe UI', Ubuntu, -apple-system, BlinkMacSystemFont, sans-serif; fill: {theme["text"]}; }}
    .lang-pct {{ font: 500 13px 'Segoe UI', Ubuntu, -apple-system, BlinkMacSystemFont, sans-serif; fill: {theme["muted"]}; }}
    .footer {{ font: 500 11px 'Segoe UI', Ubuntu, -apple-system, BlinkMacSystemFont, sans-serif; fill: {theme["muted"]}; }}
  </style>
  <rect x="0.5" y="0.5" width="459" height="194" rx="8" fill="{theme["bg"]}" stroke="{theme["border"]}"/>
  <text x="24" y="34" class="title">Most Used Languages</text>
  <g transform="translate(24, 56)" clip-path="url(#lang-bar-clip)">
    <rect x="0" y="0" width="{bar_w:.0f}" height="10" fill="{theme["bar_bg"]}"/>
    {"".join(bar_parts)}
  </g>
  {"".join(legend_parts)}
  <text x="436" y="180" text-anchor="end" class="footer">Updated {now}</text>
</svg>
"""


def fetch_own_repos() -> list[dict]:
    repos = api_get(f"https://api.github.com/users/{USERNAME}/repos?per_page=100&type=owner&sort=pushed")
    if not isinstance(repos, list):
        return []
    return [
        r
        for r in repos
        if not r.get("fork")
        and not r.get("private")
        and r.get("name", "").lower() != USERNAME.lower()
    ]


def fetch_upstream_prs() -> list[dict]:
    prs = api_get(
        f"https://api.github.com/search/issues?q=author:{USERNAME}+type:pr+is:public+-user:{USERNAME}&sort=updated&order=desc&per_page=10"
    )
    return prs.get("items", []) if isinstance(prs, dict) else []


def format_activity(own_repos: list[dict], pr_items: list[dict]) -> str:
    entries: list[tuple[str, str]] = []
    for r in own_repos[:5]:
        full = r["full_name"]
        try:
            releases = api_get(f"https://api.github.com/repos/{full}/releases?per_page=1")
            if isinstance(releases, list) and releases:
                rel = releases[0]
                ts = str(rel.get("published_at") or rel.get("created_at") or "")
                tag = rel.get("tag_name", "")
                url = rel.get("html_url", f"https://github.com/{full}/releases")
                entries.append((ts, f"- **Release** [{full} `{tag}`]({url}) ({ts[:10]})"))
        except urllib.error.URLError:
            pass
        try:
            commits = api_get(f"https://api.github.com/repos/{full}/commits?per_page=1")
            if isinstance(commits, list) and commits:
                c = commits[0]
                sha = str(c.get("sha", ""))[:7]
                msg = str(c.get("commit", {}).get("message", "")).splitlines()[0].strip()
                ts = str(c.get("commit", {}).get("committer", {}).get("date", ""))
                url = c.get("html_url", f"https://github.com/{full}")
                entries.append((ts, f"- **Commit** [{full}@{sha}]({url}) — {msg} ({ts[:10]})"))
        except urllib.error.URLError:
            pass

    for pr in pr_items[:5]:
        repo_url = pr.get("repository_url", "")
        repo_name = "/".join(repo_url.rstrip("/").split("/")[-2:])
        number = pr.get("number")
        title = pr.get("title", "").strip()
        html_url = pr.get("html_url", "")
        pr_meta = pr.get("pull_request") if isinstance(pr.get("pull_request"), dict) else {}
        if pr_meta.get("merged_at"):
            state = "merged"
        else:
            state = pr.get("state", "open")
        ts = str(pr_meta.get("merged_at") or pr.get("updated_at") or "")
        entries.append(
            (ts, f"- **Upstream PR ({state})** [{repo_name}#{number}]({html_url}) — {title} ({ts[:10]})")
        )

    entries.sort(key=lambda item: item[0], reverse=True)
    if not entries:
        return "- Actively building open-source Rust and Python security tools."
    return "\n".join(line for _, line in entries[:8])


def main() -> None:
    gql = api_graphql(GRAPHQL_QUERY, {"login": USERNAME})
    user = gql["data"]["user"]
    cc = user["contributionsCollection"]

    lang_totals: dict[str, tuple[str, int]] = {}
    stars = 0
    for repo in user["repositories"]["nodes"]:
        stars += int(repo["stargazerCount"])
        if repo["name"].lower() == USERNAME.lower():
            continue
        for edge in repo["languages"]["edges"]:
            name = edge["node"]["name"]
            color = edge["node"]["color"] or "#8b949e"
            size = int(edge["size"])
            prev_color, prev_size = lang_totals.get(name, (color, 0))
            lang_totals[name] = (prev_color, prev_size + size)

    langs_sorted = sorted(
        [(name, color, size) for name, (color, size) in lang_totals.items()],
        key=lambda item: (-item[2], item[0]),
    )

    stats = {
        "stars": stars,
        "commits": int(cc["totalCommitContributions"]),
        "prs": int(user["pullRequests"]["totalCount"]),
        "issues": int(user["issues"]["totalCount"]),
        "reviews": int(cc["totalPullRequestReviewContributions"]),
        "followers": int(user["followers"]["totalCount"]),
        "contributed_to": int(user["repositoriesContributedTo"]["totalCount"]),
        "contributions": int(cc["contributionCalendar"]["totalContributions"]),
    }
    grade, progress = calculate_rank(
        commits=stats["commits"],
        prs=stats["prs"],
        issues=stats["issues"],
        reviews=stats["reviews"],
        stars=stats["stars"],
        followers=stats["followers"],
    )

    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    for mode, theme in THEMES.items():
        (ASSETS_DIR / f"stats-{mode}.svg").write_text(
            render_stats_svg(stats, grade, progress, theme), encoding="utf-8"
        )
        (ASSETS_DIR / f"langs-{mode}.svg").write_text(
            render_langs_svg(langs_sorted, theme), encoding="utf-8"
        )

    own_repos = fetch_own_repos()
    pr_items = fetch_upstream_prs()
    content = README_PATH.read_text(encoding="utf-8")
    content = replace_block(content, "ACTIVITY", format_activity(own_repos, pr_items))
    README_PATH.write_text(content, encoding="utf-8")
    print(f"Generated SVG cards (grade={grade}, stars={stars}, commits={stats['commits']}, prs={stats['prs']}) and updated README.md")


if __name__ == "__main__":
    main()
