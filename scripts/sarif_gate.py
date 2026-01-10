#!/usr/bin/env python3
import json, sys
from pathlib import Path

def load_results(path: Path):
    data = json.loads(path.read_text(encoding="utf-8"))
    runs = data.get("runs", [])
    return (runs[0].get("results", []) if runs else []) or []

def count(results):
    levels = {"error": 0, "warning": 0, "note": 0, "none": 0}
    for r in results:
        lvl = (r.get("level") or "none").lower()
        if lvl not in levels: lvl = "none"
        levels[lvl] += 1
    return levels, len(results)

def main():
    semgrep = Path("semgrep.sarif")
    gitleaks = Path("gitleaks.sarif")
    osv = Path("osv.sarif")

    fail = []

    if gitleaks.exists():
        _, total = count(load_results(gitleaks))
        if total > 0:
            fail.append(f"Gitleaks found {total} secret finding(s).")

    if osv.exists():
        _, total = count(load_results(osv))
        if total > 0:
            fail.append(f"OSV found {total} vulnerable dependency finding(s).")

    if semgrep.exists():
        levels, _ = count(load_results(semgrep))
        if levels["error"] > 0:
            fail.append(f"Semgrep has {levels['error']} error-level finding(s).")

    if fail:
        print("❌ Security gate failed:")
        for r in fail:
            print(f"- {r}")
        sys.exit(1)

    print("✅ Security gate passed.")

if __name__ == "__main__":
    main()
