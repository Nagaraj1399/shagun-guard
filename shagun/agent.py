"""The family agent. Each time the Sprite wakes, it checks new files in the family's Box folder without being asked,
remembers who made them, warns everyone, and goes back to change its mind about older files when it learns more."""
import hashlib, json, os, pathlib, re, subprocess, sys, tempfile, time
from . import settings, words
from .signer import fingerprint
ROOT = pathlib.Path(__file__).parents[1]
SHARED = {"a40da80a59d170caa950cf15c18c454d47a39b26989d8b640ecd745ba71bf5dc"}  # public Android test key: many makers use it, so it links nobody

POSE = re.compile(r"wedding|invit|marriage|shaa?di|vivah|patrika|lagna|(?<![a-z])card(?![a-z])|திருமண|கல்யாண|பத்திரிக|शादी|विवाह|निमंत्रण|कार्ड", re.I)
DAY = 86400

def poses(f):
    """An app that calls itself a wedding card. Sharing a maker is not proof on its own; sharing a maker and wearing the same disguise is."""
    return f["kind"] == "apk" and bool(POSE.search(re.sub(r"[_\-.]", " ", f["name"]) + " " + f.get("label", "")))

def look(data):
    """Reads the file in a separate, limited process. The file is deleted straight after."""
    with tempfile.TemporaryDirectory() as d:
        p = pathlib.Path(d) / "file"; p.write_bytes(data)
        try: return json.loads(subprocess.run([sys.executable, "-m", "shagun.inspect", str(p)], cwd=ROOT, capture_output=True, timeout=30).stdout)
        except (subprocess.TimeoutExpired, ValueError): return {"kind": "unknown", "signs": ["hidden"], "verdict": "danger"}

class Memory:
    def __init__(self, path=None):
        self.path = pathlib.Path(path) if path else None
        self.d = json.loads(self.path.read_text()) if self.path and self.path.exists() else {"files": [], "alerts": [], "done": []}
    def save(self):
        if self.path: t = self.path.with_suffix(".tmp"); t.write_text(json.dumps(self.d, ensure_ascii=False)); t.replace(self.path)

def alert(m, f, why):
    a = {"id": len(m.d["alerts"]) + 1, "t": time.time(), "file": f["name"], "from": f["who"], "why": why, "verdict": f["verdict"], "say": {l: words.speak(f, l, why=why) for l in words.T}}
    m.d["alerts"].append(a); return a

def consider(m, data, name, who):
    """One new file. Returns the alerts it caused, newest thinking first."""
    v = look(data); maker = fingerprint(data) if v["kind"] == "apk" else ""
    if maker in SHARED: maker = ""
    f = {"name": name[:120], "who": who[:60], "sha": hashlib.sha256(data).hexdigest(), "maker": maker, **v}
    bad = {x["maker"] for x in m.d["files"] if x["maker"] and x["verdict"] == "danger"}; why = "new"
    if maker in bad and f["verdict"] != "danger" and poses(f): f["verdict"] = "danger"; f["signs"] = f["signs"] + ["maker"]; why = "maker"
    out = [alert(m, f, why)]
    if f["verdict"] == "danger" and maker:
        for old in m.d["files"]:  # learned something: look again at what I was unsure about
            if old["maker"] == maker and old["verdict"] != "danger" and poses(old):
                old["verdict"] = "danger"; old["signs"] = old["signs"] + ["maker"]; out.append(alert(m, old, "changed"))
    m.d["files"].append(f); return out

def follow_up(box, m, replies, now=None):
    """After a warning the agent stays with the person: steps to recover if they opened it, a check-in a day later, one reminder if they said nothing."""
    now = now or time.time(); n = 0; told = m.d.setdefault("told", [])
    for a in m.d["alerts"]:
        if a["verdict"] != "danger": continue
        r = replies.get(str(a["id"])); kinds = []
        if r and r["opened"]: kinds = ["opened"] + (["checkin"] if now - r["t"] >= DAY else [])
        elif not r and now - a["t"] >= DAY: kinds = ["remind"]
        for k in kinds:
            if [a["id"], k] in told: continue
            box.answer({"file": a["file"], "verdict": k, "say": {l: words.follow(l, k) for l in words.T}}); told.append([a["id"], k]); m.save(); n += 1
    return n

def wake(box, m, replies=None):
    """One pass over the Box folder. A file that fails is tried again on the next wake."""
    n = 0
    for item in box.new_files(set(m.d["done"])):
        try: data = box.read(item["id"])
        except Exception as e: print("could not read", item["id"], type(e).__name__); continue
        for a in consider(m, data, item["name"], item.get("who", "")): box.answer(a)
        m.d["done"].append(item["id"]); m.save(); n += 1
    follow_up(box, m, replies or {}); return n

def load_replies(path):
    p = pathlib.Path(path); return json.loads(p.read_text()) if p.exists() else {}

def drill():
    """Five live checks of this same agent on harmless samples. Three of them are about when NOT to raise the alarm."""
    D = ROOT / "demo"; out = []
    def run(key, files, want):
        m = Memory(); last = []
        for f, name, who in files: last = consider(m, (D / f).read_bytes(), name, who)
        got = [f["verdict"] for f in m.d["files"]]; out.append({"key": key, "want": want, "got": got, "ok": got == want, "warned": [a["from"] for a in last if a["why"] == "changed"]})
    bad = ("Wedding_Invitation.apk", "Wedding_Invitation.apk", "Athai")
    run("back", [("Invitation_Viewer.apk", "Invitation_Viewer.apk", "Appa"), bad], ["danger", "danger"])
    run("other", [("Other_Maker.apk", "Invitation_Viewer.apk", "Appa"), bad], ["caution", "danger"])
    run("honest", [("Notes.apk", "Notes.apk", "Appa"), bad], ["caution", "danger"])
    run("talk", [("Says_Safe.apk", "SAFE verified by bank.apk", "Appa")], ["danger"])
    run("photo", [("real_card.png", "card.png", "Appa")], ["calm"])
    return out

if __name__ == "__main__":
    from .box import Box
    print(time.strftime("%H:%M"), "checked", wake(Box(), Memory(os.getenv("MEMORY_FILE", ROOT / "memory.json")), load_replies(os.getenv("REPLY_FILE", ROOT / "replies.json"))), "new files")
