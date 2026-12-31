"""Starts the Mac work for finished releases (v1.5.1), used by .github/workflows/retry-macs.yml.

No pull request and no release uses a Mac, because GitHub has too few of them. Everything
that needs one is in mac-files.yml. This script

* starts mac-files.yml for the newest release if its Mac or iPhone files are missing –
  once, and only while no release is being built;
* starts jobs again that GitHub cancelled because no Mac was free. A job that did get
  a Mac and failed there is a real error and is never repeated.
"""

from __future__ import annotations

import json
import os
import subprocess
from datetime import datetime, timedelta, timezone

from release_notes import LATER

WORKFLOW = "mac-files.yml"
MAX_ATTEMPTS = 10
MAX_AGE = timedelta(days=3)


def never_got_a_mac(job: dict) -> bool:
    return (job.get("conclusion") == "cancelled" and not job.get("steps")
            and any(label.startswith(("macos", "xcode")) for label in job.get("labels") or []))


def worth_a_look(run: dict, now: datetime) -> bool:
    created = datetime.fromisoformat(run["created_at"].replace("Z", "+00:00"))
    return (run["status"] == "completed" and run["conclusion"] in ("failure", "cancelled")
            and run["run_attempt"] < MAX_ATTEMPTS and now - created < MAX_AGE)


def needs_mac_files(release: dict, mac_runs: list[dict], release_runs: list[dict]) -> bool:
    """True if the newest release lacks files, nobody has started them yet and no release is being built."""
    tag = release["tag_name"]
    names = {asset["name"] for asset in release["assets"]}
    if all(f"SteamIdleAutomation-{tag}-{name}" in names for name in LATER):
        return False
    if any(f"({tag})" in run["display_title"] for run in mac_runs):
        return False
    return all(run["status"] == "completed" for run in release_runs)


def _api(path: str, *extra: str) -> dict:
    out = subprocess.run(["gh", "api", path, *extra], check=True, capture_output=True, text=True).stdout
    return json.loads(out) if out.strip() else {}


def main() -> int:
    repo = f"repos/{os.environ['GITHUB_REPOSITORY']}"
    now = datetime.now(timezone.utc)
    errors = 0

    def start(what: str, path: str, *fields: str) -> None:
        nonlocal errors
        print(what)
        try:
            _api(path, "-X", "POST", *fields)
        except subprocess.CalledProcessError as exc:
            errors += 1
            print(f"::warning::did not work: {exc.stderr.strip()}")

    mac_runs = _api(f"{repo}/actions/workflows/{WORKFLOW}/runs?event=workflow_dispatch&per_page=50")["workflow_runs"]
    for run in reversed(mac_runs):  # oldest first
        if not worth_a_look(run, now):
            continue
        jobs = _api(f"{repo}/actions/runs/{run['id']}/jobs?per_page=100")["jobs"]
        missing = [job["name"] for job in jobs if never_got_a_mac(job)]
        if missing:
            start(f"{run['display_title']} – starting again: {', '.join(missing)}",
                  f"{repo}/actions/runs/{run['id']}/rerun-failed-jobs")

    release = _api(f"{repo}/releases/latest")
    release_runs = _api(f"{repo}/actions/workflows/release.yml/runs?per_page=20")["workflow_runs"]
    if needs_mac_files(release, mac_runs, release_runs):
        version = release["tag_name"].lstrip("v")
        start(f"v{version} – starting the Mac and iPhone files",
              f"{repo}/actions/workflows/{WORKFLOW}/dispatches",
              "-f", "ref=main", "-f", f"inputs[version]={version}", "-f", "inputs[part]=everything")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
