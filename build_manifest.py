"""Scans the files/ folder and writes manifest.json so the site can list everything."""
import json, os, sys, datetime

ROOT = sys.argv[1] if len(sys.argv) > 1 else "files"
OUT = sys.argv[2] if len(sys.argv) > 2 else "manifest.json"

files = []
for folder, dirs, names in os.walk(ROOT):
    dirs[:] = sorted(d for d in dirs if not d.startswith("."))
    for name in sorted(names):
        if name.startswith("."):
            continue
        full = os.path.join(folder, name)
        rel = os.path.relpath(full, ROOT).replace(os.sep, "/")
        stat = os.stat(full)
        files.append({
            "path": rel,
            "size": stat.st_size,
            "modified": datetime.datetime.fromtimestamp(stat.st_mtime, datetime.timezone.utc).isoformat(),
        })

with open(OUT, "w", encoding="utf-8") as f:
    json.dump({"generated": datetime.datetime.now(datetime.timezone.utc).isoformat(), "files": files}, f)

print(f"Indexed {len(files)} files")
