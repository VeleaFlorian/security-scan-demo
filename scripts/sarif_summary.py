#!/usr/bin/env python3
import json, sys
from pathlib import Path

def load(path: Path) -> dict:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as e:
        return {"_error": str(e)}

def results(data: dict):
    if "_error" in data:
        return [], {"error": 1, "warning": 0, "note": 0, "none": 0}, data["_error"]
    runs = data.get("runs", [])
    res = (runs[0].get("results", []) if runs else []) or []
    levels = {"error": 0, "warning": 0, "note": 0, "none": 0}
    items = []
    for r in res:
        lvl = (r.get("level") or "none").lower()
        if lvl not in levels: lvl = "none"
        levels[lvl] += 1
        rule = r.get("ruleId", "unknown")
        msg = ((r.get("message") or {}).get("text") or "").replace("\n", " ")[:160]
        loc = ""
        locs = r.get("locations") or []
        if locs:
            phys = locs[0].get("physicalLocation") or {}
            uri = (phys.get("artifactLocation") or {}).get("uri", "")
            line = (phys.get("region") or {}).get("startLine")
            loc = f"{uri}:{line}" if line else uri
        items.append((lvl, rule, loc, msg))
    return res, levels, items[:10]

def main(paths):
    print("## 🔒 Security Scan Summary\n")
    print("| Tool | Errors | Warnings | Notes | Total |")
    print("|---|---:|---:|---:|---:|")

    tool_items = []
    for p in paths:
        path = Path(p)
        data = load(path)
        res, lv, extra = results(data)
        total = len(res) if "_error" not in data else 0
        print(f"| {path.name} | {lv['error']} | {lv['warning']} | {lv['note']} | {total} |")
        if isinstance(extra, str):
            tool_items.append((path.name, [("error", "sarif-parse", "", extra)]))
        else:
            tool_items.append((path.name, extra))

    print("\n### Top findings (first 10 per tool)\n")
    for name, items in tool_items:
        print(f"**{name}**")
        if not items:
            print("- ✅ No findings\n")
            continue
        for lvl, rule, loc, msg in items:
            loc_part = f" (`{loc}`)" if loc else ""
            print(f"- **{lvl.upper()}** `{rule}`{loc_part} — {msg}")
        print()

if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("Usage: sarif_summary.py <sarif files...>")
    main(sys.argv[1:])
