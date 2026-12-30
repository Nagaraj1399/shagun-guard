"""Box through the Sprites connector. The Box key never enters the Sprite, so no Authorization header is sent here."""
import json, os, subprocess, time, urllib.request, uuid
from . import settings
MAX = 60_000_000

def gateway():
    r = subprocess.run(["sprite-env", "connectors", "find", "box"], capture_output=True, text=True, timeout=10); d = json.loads(r.stdout)
    if d.get("match") != "connected": raise RuntimeError("Box is not connected to this Sprite: " + str(d.get("next_step", d.get("match"))))
    return d["connector"]["gateway_base_url"].rstrip("/")

class Box:
    """INBOX and ANSWERS are Box folder ids. The two paths match the connector page; change them if Fly.io does."""
    def __init__(self, base=None):
        self.base = base or gateway(); self.inbox = os.environ["BOX_INBOX"]; self.answers = os.environ["BOX_ANSWERS"]
        self.api = os.getenv("BOX_API_PATH", "/2.0"); self.up = os.getenv("BOX_UPLOAD_PATH", "/upload/files/content")
    def _open(self, path, body=None, head={}): return urllib.request.urlopen(urllib.request.Request(self.base + path, body, head), timeout=60)
    def _items(self, folder):
        off = 0
        while True:
            with self._open(f"{self.api}/folders/{int(folder)}/items?fields=id,name,type,size,created_by&limit=200&offset={off}") as r: d = json.load(r)
            yield from d["entries"]; off += 200
            if off >= d["total_count"]: return
    def new_files(self, done):
        """Files in the inbox, and in one folder per person inside it: Family Inbox/Appa/card.apk came from Appa."""
        for x in list(self._items(self.inbox)):
            person = x["type"] == "folder"
            for f in (list(self._items(x["id"])) if person else [x]):
                if f["type"] == "file" and f["id"] not in done and f.get("size", 0) <= MAX:
                    yield {"id": f["id"], "name": f["name"], "who": x["name"] if person else (f.get("created_by") or {}).get("name", "")}
    def read(self, i):
        with self._open(f"{self.api}/files/{int(i)}/content") as r: b = r.read(MAX + 1)
        if len(b) > MAX: raise ValueError("too large")
        return b
    def answer(self, a):
        """The warning, as a text file in the family's answers folder."""
        name = f"{time.strftime('%Y%m%d-%H%M%S')}-{uuid.uuid4().hex[:6]}-{a['verdict']}.txt"
        text = "\n\n".join("\n".join(x for x in [s["title"], a["file"], s["why"], s["what"], *("- " + x for x in s["signs"]), s["do"]] if x) for s in a["say"].values())
        self.put(self.answers, name, text.encode(), "text/plain; charset=utf-8")
    def put(self, folder, name, data, kind="application/octet-stream"):
        b = uuid.uuid4().hex; meta = json.dumps({"name": name, "parent": {"id": str(folder)}})
        body = (f'--{b}\r\nContent-Disposition: form-data; name="attributes"\r\n\r\n{meta}\r\n--{b}\r\nContent-Disposition: form-data; name="file"; filename="{name}"\r\n'
                f'Content-Type: {kind}\r\n\r\n').encode() + data + f"\r\n--{b}--\r\n".encode()
        self._open(self.up, body, {"Content-Type": f"multipart/form-data; boundary={b}"}).close()
    def folder(self, parent, name):
        """The id of a folder, made if it is not there yet."""
        for x in self._items(parent):
            if x["type"] == "folder" and x["name"] == name: return x["id"]
        with self._open(f"{self.api}/folders", json.dumps({"name": name, "parent": {"id": str(parent)}}).encode(), {"Content-Type": "application/json"}) as r: return json.load(r)["id"]
