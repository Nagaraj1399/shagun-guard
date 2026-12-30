"""Looks inside a forwarded file without installing or running it. Prints one JSON verdict.

Run as a separate process (python3 -m shagun.inspect FILE) so a hostile file can only hurt this process.
"""
import io, json, re, sys, zipfile
from . import axml
P = "android.permission."
PERMS = {"RECEIVE_SMS": "sms", "READ_SMS": "sms", "RECEIVE_MMS": "sms", "SEND_SMS": "sendsms", "READ_CONTACTS": "contacts",
         "REQUEST_INSTALL_PACKAGES": "install", "SYSTEM_ALERT_WINDOW": "overlay", "CALL_PHONE": "calls", "READ_CALL_LOG": "calls"}
BIND = {"BIND_NOTIFICATION_LISTENER_SERVICE": "notif", "BIND_ACCESSIBILITY_SERVICE": "access", "BIND_DEVICE_ADMIN": "admin"}
STRONG = {"sms", "notif", "access", "admin", "sendsms", "install", "hidden"}  # one is enough to say danger
MAX_ENTRY = 30_000_000

def _take(z, name):
    with z.open(name) as f: d = f.read(MAX_ENTRY + 1)
    if len(d) > MAX_ENTRY: raise ValueError("entry too large")
    return d

def _apk(data, depth=0):
    out = {"kind": "apk", "package": "", "label": "", "signs": []}; signs = set()
    try:
        z = zipfile.ZipFile(io.BytesIO(data)); names = z.namelist()
        if "AndroidManifest.xml" not in names:
            inner = next((n for n in names if n.lower().endswith(".apk")), None)
            if inner and depth == 0: return _apk(_take(z, inner), 1)
            raise ValueError("no manifest")
        for tag, a in axml.parse(_take(z, "AndroidManifest.xml")):
            if tag == "manifest": out["package"] = str(a.get("package", ""))[:120]
            if tag == "application" and isinstance(a.get("label"), str): out["label"] = a["label"][:80]
            if tag.startswith("uses-permission"): signs.add(PERMS.get(str(a.get("name", "")).removeprefix(P)))
            else: signs.add(BIND.get(str(a.get("permission", "")).removeprefix(P)))
        if any(n.lower().endswith(".apk") for n in names): signs.add("install")
        for n in names:
            if re.fullmatch(r"classes\d*\.dex", n) and b"api.telegram.org/bot" in _take(z, n): signs.add("telegram")
    except Exception: signs.add("hidden")  # broken on purpose or unreadable: never call that fine
    out["signs"] = sorted(x for x in signs if x)
    out["verdict"] = "danger" if signs & STRONG else "caution"
    return out

def inspect(data):
    if data[:4] == b"PK\x03\x04":
        try: names = zipfile.ZipFile(io.BytesIO(data)).namelist()
        except Exception: return _apk(data)
        if "AndroidManifest.xml" in names or any(n.lower().endswith((".apk", ".dex")) for n in names): return _apk(data)
        return {"kind": "zip", "signs": [], "verdict": "caution"}
    if data[:3] == b"\xff\xd8\xff" or data[:8] == b"\x89PNG\r\n\x1a\n" or data[:4] == b"RIFF" and data[8:12] == b"WEBP":
        return {"kind": "picture", "signs": [], "verdict": "calm"}
    if data[4:8] == b"ftyp": return {"kind": "video", "signs": [], "verdict": "calm"}
    if data[:5] == b"%PDF-":
        active = re.search(rb"/(JavaScript|JS|Launch|EmbeddedFile|OpenAction)\b", data)
        link = re.search(rb"/URI\b", data)
        return {"kind": "pdf", "signs": ["pdfcode"] if active else ["link"] if link else [], "verdict": "caution" if active or link else "calm"}
    return {"kind": "unknown", "signs": [], "verdict": "caution"}

if __name__ == "__main__":
    import resource
    resource.setrlimit(resource.RLIMIT_AS, (768 << 20,) * 2); resource.setrlimit(resource.RLIMIT_CPU, (15,) * 2)
    print(json.dumps(inspect(open(sys.argv[1], "rb").read())))
