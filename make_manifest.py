# Regenerate and sign manifest.json. Usage: python3 make_manifest.py <version> "<notes>"
# files/ = installed for everyone. test/ = overrides installed only while launcher Test mode is on.
# native/<build>/ = code update for one installed APK build (tools/make_pack.py in vc2-modded): patches.bin, libvc2.so.
# manifest.sig = RSA-SHA256 signature of manifest.json with the APK signing key (VC2_SIGN_KEY, PEM, never committed);
# the launcher checks it against its own signing certificate and refuses native files without it.
import base64, hashlib, json, os, subprocess, sys
RAW = "https://raw.githubusercontent.com/loaffie/vc2-modded-updates/main/"
KEY = os.environ.get("VC2_SIGN_KEY", "/home/user/apk-download/tools/mod_key.pem")
def scan(base):
    out = []
    for d, _, fs in os.walk(base):
        for f in sorted(fs):
            p = os.path.join(d, f); rel = os.path.relpath(p, base).replace(os.sep, "/")
            out.append({"path": rel, "url": RAW + base + "/" + rel, "sha256": hashlib.sha256(open(p, "rb").read()).hexdigest()})
    return out
native = [dict(e, build=e["path"].split("/")[0], name=e["path"].split("/")[1]) for e in scan("native")] if os.path.isdir("native") else []
m = {"version": int(sys.argv[1]), "notes": sys.argv[2], "files": scan("files"), "test_files": scan("test"), "native": native}
data = json.dumps(m, indent=1).encode()
open("manifest.json", "wb").write(data)
sig = subprocess.run(["openssl", "dgst", "-sha256", "-sign", KEY], input=data, capture_output=True, check=True).stdout
open("manifest.sig", "w").write(base64.b64encode(sig).decode())
print(len(m["files"]), "files,", len(m["test_files"]), "test files,", len(native), "native files, signed")
