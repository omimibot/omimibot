#!/usr/bin/env python3
"""Refresh public repository stats and recent GitHub activity in README.md."""

from __future__ import annotations

import datetime as dt
import json
import os
import re
import urllib.error
import urllib.request
from pathlib import Path

USERNAME = os.environ.get("GITHUB_PROFILE_USER", "omimibot")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
README_PATH = Path(__file__).resolve().parent.parent / "README.md"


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


def replace_block(text: str, name: str, body: str) -> str:
    pattern = re.compile(
        rf"(<!-- {name}:START -->).*?(<!-- {name}:END -->)",
        re.DOTALL,
    )
    replacement = f"\\1\n{body.strip()}\n\\2"
    updated, count = pattern.subn(replacement, text, count=1)
    if count != 1:
        raise RuntimeError(f"Missing marker pair for {name}")
    return updated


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


def format_stats(own_repos: list[dict], pr_items: list[dict]) -> str:
    lang_bytes: dict[str, int] = {}
    total_stars = 0
    for r in own_repos:
        total_stars += int(r.get("stargazers_count", 0))
        langs_url = r.get("languages_url")
        if langs_url:
            try:
                langs = api_get(langs_url)
                if isinstance(langs, dict):
                    for lang, n in langs.items():
                        lang_bytes[lang] = lang_bytes.get(lang, 0) + int(n)
            except urllib.error.URLError:
                pass

    total_bytes = sum(lang_bytes.values()) or 1
    top_langs = sorted(lang_bytes.items(), key=lambda kv: (-kv[1], kv[0]))[:5]
    lang_summary = ", ".join(
        f"{lang} ({round(100 * n / total_bytes)}%)" for lang, n in top_langs
    ) or "Rust, Python"

    open_prs = sum(1 for item in pr_items if item.get("state") == "open")
    closed_prs = len(pr_items) - open_prs
    pr_detail = f"{len(pr_items)} ({open_prs} open" + (
        f", {closed_prs} closed/merged)" if closed_prs else ")"
    )

    now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d UTC")
    lines = [
        "| Metric | Value |",
        "|---|---|",
        f"| Original public projects | {len(own_repos)} |",
        f"| Language breakdown (own repos) | {lang_summary} |",
        f"| Published packages | [`reproof`](https://crates.io/crates/reproof) (crates.io) |",
        f"| Upstream pull requests | {pr_detail} |",
    ]
    if total_stars > 0:
        lines.append(f"| Total stars (original repos) | {total_stars} |")
    lines.append(f"| Snapshot updated | {now} |")
    return "\n".join(lines)


def format_activity(own_repos: list[dict], pr_items: list[dict]) -> str:
    entries: list[tuple[str, str]] = []

    for r in own_repos[:5]:
        full = r["full_name"]
        try:
            releases = api_get(f"https://api.github.com/repos/{full}/releases?per_page=1")
            if isinstance(releases, list) and releases:
                rel = releases[0]
                ts = str(rel.get("published_at") or rel.get("created_at") or "")
                date = ts[:10]
                tag = rel.get("tag_name", "")
                url = rel.get("html_url", f"https://github.com/{full}/releases")
                entries.append((ts, f"- **Release** [{full} `{tag}`]({url}) ({date})"))
        except urllib.error.URLError:
            pass

        try:
            commits = api_get(f"https://api.github.com/repos/{full}/commits?per_page=1")
            if isinstance(commits, list) and commits:
                c = commits[0]
                sha = str(c.get("sha", ""))[:7]
                msg = str(c.get("commit", {}).get("message", "")).splitlines()[0].strip()
                ts = str(c.get("commit", {}).get("committer", {}).get("date", ""))
                date = ts[:10]
                url = c.get("html_url", f"https://github.com/{full}")
                entries.append((ts, f"- **Commit** [{full}@{sha}]({url}) — {msg} ({date})"))
        except urllib.error.URLError:
            pass

    for pr in pr_items[:5]:
        repo_url = pr.get("repository_url", "")
        repo_name = "/".join(repo_url.rstrip("/").split("/")[-2:])
        number = pr.get("number")
        title = pr.get("title", "").strip()
        html_url = pr.get("html_url", "")
        state = pr.get("state", "open")
        ts = str(pr.get("updated_at", ""))
        date = ts[:10]
        entries.append(
            (ts, f"- **Upstream PR ({state})** [{repo_name}#{number}]({html_url}) — {title} ({date})")
        )

    entries.sort(key=lambda item: item[0], reverse=True)
    if not entries:
        return "- Actively building open-source Rust and Python security tools."
    return "\n".join(line for _, line in entries[:8])


def main() -> None:
    own_repos = fetch_own_repos()
    pr_items = fetch_upstream_prs()
    content = README_PATH.read_text(encoding="utf-8")
    content = replace_block(content, "STATS", format_stats(own_repos, pr_items))
    content = replace_block(content, "ACTIVITY", format_activity(own_repos, pr_items))
    README_PATH.write_text(content, encoding="utf-8")
    print(f"Updated {README_PATH}")


if __name__ == "__main__":
    main()
