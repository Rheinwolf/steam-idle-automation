"""Prints the id of the newest iPhone simulator, the plain "Pro" model if there is one."""
import json
import subprocess
import sys

found = []
for runtime, devices in json.loads(subprocess.check_output(["xcrun", "simctl", "list", "devices", "available", "-j"]))["devices"].items():
    if "iOS" in runtime:
        version = tuple(int(x) for x in runtime.rsplit("iOS-", 1)[-1].split("-") if x.isdigit())
        found += [(version, d["name"].endswith(" Pro"), d["name"], d["udid"]) for d in devices if d["name"].startswith("iPhone")]
if not found:
    sys.exit("::error::no iPhone simulator")
print(max(found)[3])
