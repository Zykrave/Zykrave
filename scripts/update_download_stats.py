#!/usr/bin/env python3
"""Refresh APK download totals in the Zykrave profile README."""
import json
import os
import re
import urllib.error
import urllib.request
from datetime import datetime, timezone

OWNER = "Zykrave"
REPOSITORIES = [
    ("Anirumy", "Anirumy"),
    ("ToolixHub", "ToolixHub"),
    ("Yorune", "Yorune"),
    ("Kakushi-board", "Kakushi-board"),
    ("Tsubaky Media", "Tsubaky-Media"),
    ("CleanSwipe", "CleanSwipe-releases"),
    ("Kuro", "aniyomi-Kuro"),
]
README = "README.md"
START = "<!-- DOWNLOAD-STATS:START -->"
END = "<!-- DOWNLOAD-STATS:END -->"


def github_json(url):
    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "Zykrave-Download-Stats",
    }
    token = os.getenv("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def collect():
    rows = []
    grand_total = 0
    for display_name, repository in REPOSITORIES:
        page = 1
        apk_assets = []
        latest_tag = "—"
        latest_url = f"https://github.com/{OWNER}/{repository}/releases"
        while True:
            url = f"https://api.github.com/repos/{OWNER}/{repository}/releases?per_page=100&page={page}"
            releases = github_json(url)
            if not releases:
                break
            if page == 1 and releases:
                latest_tag = releases[0].get("tag_name", "—")
                latest_url = releases[0].get("html_url", latest_url)
            for release in releases:
                for asset in release.get("assets", []):
                    if asset.get("name", "").lower().endswith(".apk"):
                        apk_assets.append(asset)
            if len(releases) < 100:
                break
            page += 1
        total = sum(int(asset.get("download_count", 0)) for asset in apk_assets)
        grand_total += total
        rows.append((display_name, total, latest_tag, latest_url))
    return grand_total, rows


def main():
    total, rows = collect()
    checked = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    lines = [
        f"**{total:,}** total APK downloads across **{len(rows)}** tracked apps.",
        "",
        "| App | APK downloads | Latest release |",
        "|:--|--:|:--|",
    ]
    for name, count, tag, url in rows:
        lines.append(f"| [{name}](https://github.com/{OWNER}/{REPOSITORIES[[r[0] for r in REPOSITORIES].index(name)][1]}) | **{count:,}** | [{tag}]({url}) |")
    lines += ["", f"<sub>Last refreshed: {checked}</sub>"]
    generated = "\n".join(lines)

    with open(README, "r", encoding="utf-8") as file:
        readme = file.read()
    pattern = re.compile(re.escape(START) + r"[\s\S]*?" + re.escape(END))
    replacement = START + "\n" + generated + "\n" + END
    updated, count = pattern.subn(lambda _: replacement, readme, count=1)
    if count != 1:
        raise SystemExit("Download stats markers were not found in README.md")
    if updated != readme:
        with open(README, "w", encoding="utf-8") as file:
            file.write(updated)
        print(f"Updated README: {total:,} APK downloads.")
    else:
        print("README is already up to date.")


if __name__ == "__main__":
    main()
