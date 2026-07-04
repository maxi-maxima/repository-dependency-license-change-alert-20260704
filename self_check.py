#!/usr/bin/env python
import subprocess, sys, json
cmd=[sys.executable, 'repository_dependency_license_change_alert.py'] + ['examples/before.json','examples/after.json']
r=subprocess.run(cmd, text=True, capture_output=True)
print(r.stdout, end='')
if r.stderr:
    print(r.stderr, file=sys.stderr, end='')
if r.returncode != 1:
    print(f"expected exit code 1, got {r.returncode}", file=sys.stderr)
    raise SystemExit(1)
print("SELF_CHECK_OK")
