"""Prints the id of the newest iPhone simulator, the plain "Pro" model if there is one.

A folding iPhone comes last: it has two displays, and a screenshot then needs to know which one."""
import json
import subprocess
import sys

found = []
for runtime, devices in json.loads(subprocess.check_output(["xcrun", "simctl", "list", "devices", "available", "-j"]))["devices"].items():
    if "iOS" in runtime:
        version = tuple(int(x) for x in runtime.rsplit("iOS-", 1)[-1].split("-") if x.isdigit())
        found += [("Duo" not in d["name"] and version >= (26,), d["name"].endswith(" Pro") and version >= (27,), version, d["name"], d["udid"]) for d in devices if d["name"].startswith("iPhone")]
if not found:
    sys.exit("::error::no iPhone simulator")
for f in sorted(found, reverse=True)[:12]:
    print(".".join(map(str, f[2])), f[3], file=sys.stderr)
print(max(found)[4])
