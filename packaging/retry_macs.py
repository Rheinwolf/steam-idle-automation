"""Catch up on Mac jobs after a release (v3.9.4), used by .github/workflows/retry-macs.yml.

GitHub has too few Macs: a job that waits too long is cancelled before it got one.
Releases do not wait for the Macs, so the missing jobs are started again here until
they have run. For the release workflow that also adds the late iPhone and Mac files
to the release they belong to. A job that did get a Mac and failed there is a real
error and is never repeated.
"""

from __future__ import annotations

import json
import os
import subprocess
from datetime import datetime, timedelta, timezone

WORKFLOWS = ("release.yml", "tests-macos.yml", "ios-native.yml")
MAX_ATTEMPTS = 10
MAX_AGE = timedelta(days=3)


def never_got_a_mac(job: dict) -> bool:
    return (job.get("conclusion") == "cancelled" and not job.get("steps")
            and any(label.startswith("macos") for label in job.get("labels") or []))


def worth_a_look(run: dict, now: datetime) -> bool:
    created = datetime.fromisoformat(run["created_at"].replace("Z", "+00:00"))
    return (run["status"] == "completed" and run["conclusion"] in ("failure", "cancelled")
            and run["run_attempt"] < MAX_ATTEMPTS and now - created < MAX_AGE)


def _api(path: str, *extra: str) -> dict:
    out = subprocess.run(["gh", "api", path, *extra], check=True, capture_output=True, text=True).stdout
    return json.loads(out) if out.strip() else {}


def main() -> int:
    repo = f"repos/{os.environ['GITHUB_REPOSITORY']}/actions"
    now = datetime.now(timezone.utc)
    errors = 0
    for workflow in WORKFLOWS:
        runs = _api(f"{repo}/workflows/{workflow}/runs?branch=main&event=push&per_page=30")["workflow_runs"]
        for run in reversed(runs):  # oldest release first
            if not worth_a_look(run, now):
                continue
            jobs = _api(f"{repo}/runs/{run['id']}/jobs?per_page=100")["jobs"]
            missing = [job["name"] for job in jobs if never_got_a_mac(job)]
            if not missing:
                continue
            print(f"{workflow}: {run['display_title']} – starting again: {', '.join(missing)}")
            try:
                _api(f"{repo}/runs/{run['id']}/rerun-failed-jobs", "-X", "POST")
            except subprocess.CalledProcessError as exc:
                errors += 1
                print(f"::warning::could not be started again: {exc.stderr.strip()}")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
