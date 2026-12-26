#!/usr/bin/env python3
"""Sync public merged upstream PR archive in README.md."""

from __future__ import annotations

from collections import defaultdict
from datetime import date, datetime, timedelta, timezone
import json
import os
from pathlib import Path
import re
import time
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
LOGIN = "easyrev"
MERGED_QUERY = f"is:pr is:public is:merged author:{LOGIN} -user:{LOGIN}"
EXCLUDED_REPOS = {"ZHDI-1/zmd"}


def github_search(query: str, page: int = 1, per_page: int = 100) -> dict:
    params = urlencode(
        {"q": query, "page": page, "per_page": per_page, "sort": "created", "order": "asc"}
    )
    req = Request(
        f"https://api.github.com/search/issues?{params}",
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": f"{LOGIN}-profile-sync",
        },
    )
    token = os.getenv("GITHUB_TOKEN") or os.getenv("GH_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")

    for attempt in range(4):
        delay = 4 * (2**attempt)
        try:
            with urlopen(req, timeout=30) as resp:
                data = json.load(resp)
            if not data.get("incomplete_results", False):
                return data
        except HTTPError as exc:
            if exc.code not in (403, 429, 500, 502, 503, 504):
                raise
            retry_after = exc.headers.get("Retry-After")
            if retry_after and retry_after.isdigit():
                delay = min(90, int(retry_after))
            elif exc.code in (403, 429):
                delay = 60
        except (URLError, TimeoutError, json.JSONDecodeError):
            pass
        if attempt < 3:
            time.sleep(delay)
    raise RuntimeError("GitHub search API unavailable or returned incomplete results.")


def collect_range(start: date, end: date) -> list[dict]:
    query = f"{MERGED_QUERY} created:{start.isoformat()}..{end.isoformat()}"
    first = github_search(query, page=1, per_page=100)
    total = int(first["total_count"])
    if total > 1000:
        if start >= end:
            raise RuntimeError(f"More than 1000 PRs on {start}")
        mid = start + timedelta(days=(end - start).days // 2)
        return collect_range(start, mid) + collect_range(mid + timedelta(days=1), end)

    items = list(first["items"])
    pages = (total + 99) // 100
    for page in range(2, pages + 1):
        items.extend(github_search(query, page=page, per_page=100)["items"])
    return items


def replace_block(text: str, marker: str, body: str) -> str:
    pattern = re.compile(
        rf"(<!-- {re.escape(marker)}:start -->)\n?.*?(<!-- {re.escape(marker)}:end -->)",
        re.DOTALL,
    )
    updated, count = pattern.subn(rf"\1\n{body}\n\2", text, count=1)
    if count != 1:
        raise RuntimeError(f"Missing marker block for {marker!r} in README.md")
    return updated


def format_archive(items: list[dict]) -> str:
    by_repo: dict[str, list[dict]] = defaultdict(list)
    seen: set[tuple[str, int]] = set()
    for item in items:
        repo = item["repository_url"].removeprefix("https://api.github.com/repos/")
        if repo in EXCLUDED_REPOS:
            continue
        num = int(item["number"])
        if (repo, num) in seen:
            continue
        seen.add((repo, num))
        by_repo[repo].append(item)

    ordered_repos = sorted(by_repo.items(), key=lambda kv: (-len(kv[1]), kv[0].lower()))
    blocks: list[str] = []
    for repo, prs in ordered_repos:
        prs_sorted = sorted(prs, key=lambda p: int(p["number"]), reverse=True)
        repo_lines = [f"**{repo}** ({len(prs_sorted)})"]
        for pr in prs_sorted:
            num = int(pr["number"])
            url = pr["html_url"]
            title = " ".join(str(pr["title"]).split())
            repo_lines.append(f"[#{num}]({url}) {title}")
        blocks.append("<br>\n".join(repo_lines))
    return "\n\n".join(blocks)


def main() -> None:
    today = datetime.now(timezone.utc).date()
    items = collect_range(date(2024, 1, 1), today)
    merges_body = format_archive(items)

    original = README.read_text(encoding="utf-8")
    updated = replace_block(original, "merges", merges_body)
    if updated != original:
        README.write_text(updated, encoding="utf-8")
        print(f"Updated README.md ({len(items)} merged PRs)")
    else:
        print(f"README.md already up to date ({len(items)} merged PRs)")


if __name__ == "__main__":
    main()
