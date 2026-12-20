"""Read the public GitHub profile, repository statistics and contribution calendar."""

import json
import os
import re
import time
from collections import Counter
from datetime import date, datetime, timezone
from html.parser import HTMLParser
from http.client import IncompleteRead
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen

USER = "TegarReskiPratama"
API = "https://api.github.com"


def _read(url):
    request = Request(url, headers={"User-Agent": f"{USER}-profile", "Accept-Language": "en"})
    if url.startswith(API + "/"):
        token = os.environ.get("GITHUB_TOKEN")
        if token:
            request.add_unredirected_header("Authorization", f"Bearer {token}")
    for attempt in range(3):
        try:
            with urlopen(request, timeout=25) as response:
                return response.read().decode("utf-8")
        except HTTPError as exc:
            if exc.code not in (500, 502, 503, 504) or attempt == 2:
                hint = " Check GitHub token permissions and rate limits." if exc.code in (401, 403, 429) else ""
                raise RuntimeError(f"GitHub returned HTTP {exc.code} for {url}.{hint}") from exc
        except (URLError, TimeoutError, ConnectionError, IncompleteRead) as exc:
            if attempt == 2:
                raise RuntimeError(f"Unable to download {url} after three attempts: {exc}") from exc
        time.sleep(2**attempt)


def _api(path, kind=dict):
    try:
        result = json.loads(_read(API + path))
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid GitHub JSON at {path}") from exc
    if not isinstance(result, kind):
        raise ValueError(f"Unexpected GitHub response at {path}")
    return result


def _number(value):
    if type(value) is not int or value < 0:
        raise ValueError("Missing or invalid GitHub statistic")
    return value


class _Calendar(HTMLParser):
    """Join calendar cells to their tooltips by ID, independent of weekday row order."""

    def __init__(self):
        super().__init__()
        self.days = {}
        self.counts = {}
        self.active = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "td" and "data-date" in attrs:
            key = attrs["id"]
            if key in self.days:
                raise ValueError("Duplicate GitHub calendar cell")
            self.days[key] = (date.fromisoformat(attrs["data-date"]), int(attrs["data-level"]))
        elif tag == "tool-tip" and attrs.get("for") in self.days:
            self.active = attrs["for"]
            self.text = ""
        elif attrs.get("id") == "js-contribution-activity-description":
            self.active = "summary"
            self.text = ""

    def handle_data(self, data):
        if self.active:
            self.text += data

    def handle_endtag(self, tag):
        if not self.active or tag not in ("tool-tip", "h2"):
            return
        match = re.match(r"\s*(No|[\d,]+)\s+contributions?\b", self.text)
        if not match or self.active in self.counts:
            raise ValueError("Invalid GitHub contribution count")
        value = match[1].replace(",", "")
        self.counts[self.active] = 0 if value == "No" else int(value)
        self.active = None

    def rows(self):
        if not 365 <= len(self.days) <= 372 or self.counts.keys() != self.days.keys() | {"summary"}:
            raise ValueError("Incomplete GitHub contribution calendar")
        rows = sorted((day, self.counts[key], level) for key, (day, level) in self.days.items())
        if abs((datetime.now(timezone.utc).date() - rows[-1][0]).days) > 1:
            raise ValueError("Stale GitHub contribution calendar")
        for index, (day, count, level) in enumerate(rows):
            if (day - rows[0][0]).days != index or not 0 <= level <= 4 or bool(count) != bool(level):
                raise ValueError(f"Inconsistent GitHub contribution data on {day}")
        if sum(count for _, count, _ in rows) != self.counts["summary"]:
            raise ValueError("Daily contributions disagree with GitHub's displayed total")
        return [(day.isoformat(), count, level) for day, count, level in rows]


def collect():
    """Fetch complete current public metrics. Never replace missing values with zeros."""
    calendar = _Calendar()
    calendar.feed(_read(f"https://github.com/users/{USER}/contributions"))
    calendar.close()
    days = calendar.rows()
    profile = _api(f"/users/{USER}")
    expected = _number(profile["public_repos"])
    repos = {}
    for page in range(1, (expected + 99) // 100 + 1):
        batch = _api(f"/users/{USER}/repos?type=owner&per_page=100&page={page}", list)
        for repo in batch:
            if type(repo["fork"]) is not bool or repo["name"] in repos:
                raise ValueError("Invalid or duplicate GitHub repository")
            if repo["private"] is False and repo["owner"]["login"] == USER:
                repos[repo["name"]] = repo
    if profile["login"] != USER or len(repos) != expected:
        raise ValueError(f"Expected {expected} public repositories for {USER}, found {len(repos)}")

    originals = [repo for repo in repos.values() if repo["fork"] is False]
    languages = Counter()
    used_in = Counter()
    for repo in originals:
        name = repo["name"]
        if name.casefold() == USER.casefold():
            continue
        sizes = _api(f"/repos/{USER}/{quote(name, safe='')}/languages")
        if repo["language"] and not sizes:
            raise ValueError(f"Missing language statistics for {name}")
        for language, size in sizes.items():
            if not language or not _number(size):
                raise ValueError(f"Invalid language measurement for {name}")
            languages[language] += size
            used_in[language] += 1
    if not sum(languages.values()):
        raise ValueError("No GitHub language data available")
    return {
        "calendar": days,
        "repos": expected,
        "stars": sum(_number(repo["stargazers_count"]) for repo in originals),
        "forks": sum(_number(repo["forks_count"]) for repo in originals),
        "followers": _number(profile["followers"]),
        "languages": dict(languages.most_common()),
        "used_in": dict(used_in.most_common()),
    }
