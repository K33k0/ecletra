"""Pull the latest app versions, download links and changelogs from GitHub
and write them into the static pages in dist/.

Pages mark the parts this script owns:
  <a data-release="runzone:apk" href="...">        -> href = latest APK URL
  <span data-release="runzone:version">v1.3.1</span> -> latest version
  <span data-release="runzone:date">27 Nov 2026</span> -> latest release date
  <!--changelog:runzone--> ... <!--/changelog-->      -> changelog list

Run locally (python scripts/sync_releases.py) or in the Pages workflow.
Set GITHUB_TOKEN to avoid API rate limits. No third-party packages needed.
"""
from __future__ import annotations

import html
import json
import os
import re
import sys
import urllib.request
from datetime import datetime
from pathlib import Path

DIST = Path(__file__).resolve().parent.parent / "dist"
APPS = {
    "runzone": {"repo": "K33k0/Run-tracker", "changelog_file": "CHANGELOG.md", "apk": re.compile(r"\.apk$")},
    "zelo": {"repo": "K33k0/zelo", "changelog_file": None, "apk": re.compile(r"\.apk$")},
}
MAX_VERSIONS = 6


def get(url: str, raw: bool = False):
    req = urllib.request.Request(url, headers={"User-Agent": "forthewynne-site-build", "Accept": "application/vnd.github+json"})
    token = os.environ.get("GITHUB_TOKEN")
    if token and "api.github.com" in url:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as r:
        body = r.read().decode("utf-8")
    return body if raw else json.loads(body)


def nice_date(iso: str) -> str:
    d = datetime.fromisoformat(iso.replace("Z", "+00:00"))
    return f"{d.day} {d.strftime('%B %Y')}"


def kind(text: str) -> str:
    t = text.lower()
    if t.startswith(("fix", "stop ", "prevent", "correct")):
        return "Fix"
    if t.startswith(("add", "new", "share", "show", "record", "back up", "compare", "pause", "delete", "buzz", "capture", "save", "include", "training", "morning", "zone suggestions", "trends", "\"how it went\"", "“how it went”")):
        return "New"
    return "Improved"


def clean(text: str) -> str:
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)      # markdown links -> text
    text = re.sub(r"\*\*([^*]+)\*\*", r"\1", text)               # bold
    text = re.sub(r"`([^`]+)`", r"\1", text)
    text = re.sub(r"\s+by @\S+ in \S+$", "", text)                # PR attribution
    return text.strip()


def bullets(markdown: str) -> list[str]:
    out = []
    for line in markdown.splitlines():
        m = re.match(r"^\s*[-*]\s+(.*)", line)
        if m and "Full Changelog" not in line and "made their first contribution" not in line:
            out.append(clean(m.group(1)))
    return out


def changelog_entries(app: str, cfg: dict, releases: list[dict]) -> list[tuple[str, str, list[str]]]:
    dates = {r["tag_name"]: nice_date(r["published_at"]) for r in releases}
    entries = []
    if cfg["changelog_file"]:
        md = get(f"https://raw.githubusercontent.com/{cfg['repo']}/HEAD/{cfg['changelog_file']}", raw=True)
        for block in re.split(r"^## ", md, flags=re.M)[1:]:
            head, _, body = block.partition("\n")
            tag = head.strip().split()[0]
            items = bullets(body)
            if items:
                entries.append((tag, dates.get(tag, ""), items))
    else:
        # Per-version notes files (RELEASE-2.4.0.md) in the repo root, newest first;
        # fall back to the GitHub release body.
        files = [f["name"] for f in get(f"https://api.github.com/repos/{cfg['repo']}/contents/")
                 if re.fullmatch(r"RELEASE-[\d.]+\.md", f["name"])]
        versions = sorted((f[8:-3] for f in files), key=lambda v: [int(x) for x in v.split(".")], reverse=True)
        bodies = {r["tag_name"]: r.get("body") or "" for r in releases}
        for v in versions:
            tag = f"v{v}"
            md = get(f"https://raw.githubusercontent.com/{cfg['repo']}/HEAD/RELEASE-{v}.md", raw=True)
            items = bullets(md) or bullets(bodies.get(tag, ""))
            if items:
                entries.append((tag, dates.get(tag, ""), items))
    return entries[:MAX_VERSIONS]


def render_changelog(app: str, repo: str, entries) -> str:
    parts = []
    for tag, date, items in entries:
        lis = "".join(f'<li><span class="chg chg-{kind(i).lower()}">{kind(i)}</span> {html.escape(i)}</li>' for i in items)
        when = f' <time>{html.escape(date)}</time>' if date else ""
        parts.append(f'<article class="release"><h3>{html.escape(tag)}{when}</h3><ul>{lis}</ul></article>')
    parts.append(f'<p class="release-more"><a class="text-link" href="https://github.com/{repo}/releases" target="_blank" rel="noopener noreferrer">All releases on GitHub <span>↗</span></a></p>')
    return "".join(parts)


def main() -> int:
    data = {}
    for app, cfg in APPS.items():
        releases = [r for r in get(f"https://api.github.com/repos/{cfg['repo']}/releases?per_page=30") if not r["draft"] and not r["prerelease"]]
        latest = releases[0]
        apk = next(a["browser_download_url"] for a in latest["assets"] if cfg["apk"].search(a["name"]))
        data[app] = {
            "version": latest["tag_name"],
            "date": nice_date(latest["published_at"]),
            "apk": apk,
            "changelog": render_changelog(app, cfg["repo"], changelog_entries(app, cfg, releases)),
        }
        print(f"{app}: {latest['tag_name']} ({data[app]['date']}) {apk}")

    for page in DIST.rglob("*.html"):
        t = page.read_text(encoding="utf-8")
        orig = t
        for app, d in data.items():
            t = re.sub(rf'(data-release="{app}:apk"[^>]*?href=")[^"]*', rf"\g<1>{d['apk']}", t)
            t = re.sub(rf'(<span data-release="{app}:version">)[^<]*', rf"\g<1>{d['version']}", t)
            t = re.sub(rf'(<span data-release="{app}:date">)[^<]*', rf"\g<1>{d['date']}", t)
            t = re.sub(rf"(<!--changelog:{app}-->).*?(<!--/changelog-->)", lambda m: m.group(1) + d["changelog"] + m.group(2), t, flags=re.S)
        if t != orig:
            page.write_text(t, encoding="utf-8")
            print(f"updated {page.relative_to(DIST)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
