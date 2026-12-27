"""One number for everything (v3.0.6): commit n on main is version n, pull request n and release n.

306 commits make version 3.0.6, 1648 make 16.4.8: the last two digits stand alone, the rest is the first part.
No number is ever left out, so two things are checked:

* ``count_versions.py check`` before a merge and before a release: does VERSION fit the number of commits?
  In a pull request it is one more than ``main`` has, and the pull request carries the same number.
* ``count_versions.py audit`` every night (audit.yml): does every version have ONE finished release, ONE deployment
  and a package? Missing or double deployments are put right, everything else is reported.

Analogy: numbered seats in a cinema. ``check`` looks at the ticket at the door, ``audit`` walks through the rows
after the lights go on and counts whether every seat has exactly one person.
"""
from __future__ import annotations

import base64
import json
import os
import re
import subprocess
import sys
import urllib.parse
import urllib.request
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Iterable, Optional

ROOT = Path(__file__).resolve().parent.parent
PACKAGE = "rheinwolf/steam-idle-automation"      # on ghcr.io; a fixed name, the token goes nowhere else
BUILD_TIME = timedelta(hours=8)         # a release younger than this may still be under construction
_VERSION = re.compile(r"v?(\d+)\.(\d)\.(\d)")


def version(count: int) -> str:
    if count < 1:
        raise ValueError(f"no version for {count} commits")
    return f"{count // 100}.{count // 10 % 10}.{count % 10}"


def number(text: str) -> int:
    """The other way round. Two digits only in the first part (10.0.0 is number 1000)."""
    m = _VERSION.fullmatch(text.strip())
    if m is None:
        raise ValueError(f"not a version: {text!r}")
    major, minor, patch = map(int, m.groups())
    return major * 100 + minor * 10 + patch


def problem(found: str, commits: int, pull: Optional[int] = None) -> str:
    """Empty when everything fits. ``commits``: with this one; ``pull``: number of the pull request."""
    wanted = version(commits)
    if found.strip() != wanted:
        return f"VERSION says {found.strip()}, but this is commit {commits} on main, so it has to be {wanted}."
    if pull is not None and pull != commits:
        return f"This is version {wanted}, so the pull request needs number {commits}, not {pull}."
    return ""


def plan(commits: int, releases: Iterable[dict[str, Any]], deployments: Iterable[dict[str, Any]],
         packages: Optional[set[str]], now: datetime) -> dict[str, Any]:
    """What is wrong: ``record`` (versions without a deployment), ``delete`` (ids of the surplus ones), ``report``."""
    wanted = [version(n) for n in range(1, commits + 1)]
    known: dict[str, dict[str, Any]] = {}
    report = []
    for r in releases:
        tag = r["tag_name"]
        if not tag.startswith("v") or tag[1:] not in wanted:
            report.append(f"release {tag} belongs to no commit")
        elif not r.get("draft"):
            known[tag[1:]] = r
    by_tag: dict[str, list[dict[str, Any]]] = {}
    for d in sorted(deployments, key=lambda d: d["id"]):
        by_tag.setdefault(d["ref"], []).append(d)
    record, delete = [], []
    for v in wanted:
        release = known.get(v)
        if release is None:
            report.append(f"v{v} has no release")
            continue
        building = now - datetime.fromisoformat(release["created_at"].replace("Z", "+00:00")) < BUILD_TIME \
            or now - datetime.fromisoformat((release.get("published_at") or release["created_at"]).replace("Z", "+00:00")) < BUILD_TIME
        if building:
            continue
        if release.get("prerelease"):
            report.append(f"v{v} was never finished (still a pre-release)")
        entries = by_tag.get(f"v{v}", [])
        if not entries:
            record.append(v)
        delete += [d["id"] for d in entries[:-1]]       # the newest one knows best how the build ended
        if packages is not None and v not in packages:
            report.append(f"v{v} has no package")
    known_refs = {f"v{v}" for v in wanted}
    delete += [d["id"] for ref, ds in by_tag.items() if ref not in known_refs for d in ds]
    return {"record": record, "delete": delete, "report": report}


# -- GitHub ----------------------------------------------------------------------------------
def _gh(*args: str) -> str:
    return subprocess.run(["gh", "api", *args], check=True, capture_output=True, text=True, encoding="utf-8").stdout


def _pages(path: str) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    for page in range(1, 1000):
        batch = json.loads(_gh(f"{path}{'&' if '?' in path else '?'}per_page=100&page={page}"))
        out += batch
        if len(batch) < 100:
            break
    return out


def _packages(token: str) -> set[str]:
    """All tags of the package. The token of a workflow run opens the registry of its own repository."""
    out: set[str] = set()
    after = ""
    while True:
        query = urllib.parse.urlencode({"n": 1000, **({"last": after} if after else {})})
        req = urllib.request.Request(f"https://ghcr.io/v2/{PACKAGE}/tags/list?{query}", headers={
            "Authorization": "Bearer " + base64.b64encode(token.encode()).decode()})
        with urllib.request.urlopen(req, timeout=30) as resp:
            tags = json.load(resp).get("tags") or []
            more = bool(resp.headers.get("Link"))
        out |= set(tags)
        if not more or not tags or tags[-1] == after:
            return out
        after = tags[-1]


def _commits(ref: str) -> int:
    return int(subprocess.run(["git", "rev-list", "--count", ref], check=True, capture_output=True, text=True).stdout)


def check(ref: str, pull: Optional[int]) -> int:
    commits = _commits(ref) + (pull is not None)
    wrong = problem((ROOT / "VERSION").read_text(encoding="utf-8"), commits, pull)
    print(f"::error::{wrong}" if wrong else f"Version {version(commits)} is commit {commits}.")
    return bool(wrong)


def audit(ref: str) -> int:
    repo = os.environ["GITHUB_REPOSITORY"]
    commits = _commits(ref)
    todo = plan(commits, _pages(f"repos/{repo}/releases"), _pages(f"repos/{repo}/deployments?environment=release"),
                _packages(os.environ["GH_TOKEN"]), datetime.now(timezone.utc))
    for i in todo["delete"]:            # only an inactive deployment can be deleted
        _gh(f"repos/{repo}/deployments/{i}/statuses", "--method", "POST", "-f", "state=inactive", "--silent")
        _gh(f"repos/{repo}/deployments/{i}", "--method", "DELETE", "--silent")
    for v in todo["record"]:
        subprocess.run(["bash", str(ROOT / "packaging" / "record_deployment.sh"), v, "success"], check=True)
    kinds = Counter(re.sub(r"^(?:release )?v\S+ ", "", line) for line in todo["report"])
    lines = [f"## {commits} commits, newest version {version(commits)}", "",
             f"- Deployments added: {', '.join(todo['record']) or 'none'}", f"- Surplus deployments removed: {len(todo['delete'])}",
             *(f"- **{n}×** {kind}" for kind, n in kinds.items()), "", *(f"- {line}" for line in todo["report"])]
    print("\n".join(lines) + "\n")       # audit.yml copies this into the summary of the run
    if todo["report"]:
        print(f"::error::{len(todo['report'])} gaps, see the list above")
    return bool(todo["report"])


if __name__ == "__main__":
    if sys.argv[1:2] == ["audit"]:
        sys.exit(audit(sys.argv[2]))
    if sys.argv[1:2] == ["check"]:
        sys.exit(check(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 and sys.argv[3] else None))
    sys.exit("usage: count_versions.py check <ref> [pull request] | audit <ref>")
