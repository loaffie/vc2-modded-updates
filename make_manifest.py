# Regenerate manifest.json from files/. Usage: python3 make_manifest.py <version> "<notes>"
# Each file in files/<path> is installed to the game's data dir at <path>.
# Text files are also installed without their extension (the game may request either).
import hashlib, json, os, sys
RAW = "https://raw.githubusercontent.com/loaffie/vc2-modded-updates/main/files/"
out = []
for d, _, fs in os.walk("files"):
    for f in sorted(fs):
        p = os.path.join(d, f); rel = os.path.relpath(p, "files").replace(os.sep, "/")
        h = hashlib.sha256(open(p, "rb").read()).hexdigest()
        out.append({"path": rel, "url": RAW + rel, "sha256": h})
        base, ext = os.path.splitext(rel)
        if ext in (".yaml", ".xml", ".txt"):
            out.append({"path": base, "url": RAW + rel, "sha256": h})
json.dump({"version": int(sys.argv[1]), "notes": sys.argv[2], "files": out},
          open("manifest.json", "w"), indent=1)
print(len(out), "entries")
