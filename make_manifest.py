# Regenerate manifest.json. Usage: python3 make_manifest.py <version> "<notes>"
# files/ = installed for everyone. test/ = overrides installed only while launcher Test mode is on.
import hashlib, json, os, sys
RAW = "https://raw.githubusercontent.com/loaffie/vc2-modded-updates/main/"
def scan(base):
    out = []
    for d, _, fs in os.walk(base):
        for f in sorted(fs):
            p = os.path.join(d, f); rel = os.path.relpath(p, base).replace(os.sep, "/")
            out.append({"path": rel, "url": RAW + base + "/" + rel, "sha256": hashlib.sha256(open(p, "rb").read()).hexdigest()})
    return out
m = {"version": int(sys.argv[1]), "notes": sys.argv[2], "files": scan("files"), "test_files": scan("test")}
json.dump(m, open("manifest.json", "w"), indent=1)
print(len(m["files"]), "files,", len(m["test_files"]), "test files")
