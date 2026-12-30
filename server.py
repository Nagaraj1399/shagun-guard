"""Shagun Guard web server. python3 server.py, then open port 8080."""
import hashlib, hmac, json, os, pathlib, threading, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse
from shagun import agent, words
ROOT = pathlib.Path(__file__).parent; SEEN = pathlib.Path(os.getenv("SEEN_FILE", ROOT / "seen.json"))
REPLIES = pathlib.Path(os.getenv("REPLY_FILE", ROOT / "replies.json"))
MAX = 60_000_000; LOCK = threading.Lock(); BUSY = threading.BoundedSemaphore(2)

def check(data):
    h = hashlib.sha256(data).hexdigest()
    v = agent.look(data)
    with LOCK:  # remembers only fingerprints and counts, never names or files
        seen = json.loads(SEEN.read_text()) if SEEN.exists() else {}
        n = seen.get(h, 0); seen[h] = n + 1; SEEN.write_text(json.dumps(seen))
    return {**v, "sha256": h, "say": {l: words.speak(v, l, n) for l in words.T}}

def story():
    """The demo family: the real agent code on two sample files, with memory that starts empty each time."""
    m = agent.Memory(); D = ROOT / "demo"
    return [{"day": d, "alerts": agent.consider(m, (D / f).read_bytes(), f, w)} for d, f, w in ((1, "Invitation_Viewer.apk", "Appa"), (2, "Wedding_Invitation.apk", "Athai"))]

class H(BaseHTTPRequestHandler):
    def out(self, code, body, kind="application/json"):
        body = body if isinstance(body, bytes) else json.dumps(body, ensure_ascii=False).encode()
        self.send_response(code); self.send_header("Content-Type", kind + "; charset=utf-8"); self.send_header("Content-Length", str(len(body)))
        self.send_header("X-Content-Type-Options", "nosniff"); self.end_headers(); self.wfile.write(body)
    def do_GET(self):
        p = urlparse(self.path).path
        if p == "/": return self.out(200, (ROOT / "index.html").read_bytes(), "text/html")
        if p in ("/demo/apk", "/demo/photo"):
            return self.out(200, check((ROOT / "demo" / {"apk": "Wedding_Invitation.apk", "photo": "real_card.png"}[p[6:]]).read_bytes()))
        if p == "/demo/story": return self.out(200, story())
        if p == "/demo/drill": return self.out(200, agent.drill())
        if p == "/family":  # the real family's alerts, only with their code
            if not self.member(): return self.out(403, {"error": "Family code needed"})
            r = agent.load_replies(REPLIES); return self.out(200, [{**a, "reply": r.get(str(a["id"]))} for a in self.alerts()[-50:]])
        self.out(404, {"error": "not found"})
    def member(self):  # the code travels in a header, never in the address
        code = os.getenv("FAMILY_CODE", ""); return len(code) >= 8 and hmac.compare_digest(code.encode(), self.headers.get("X-Family-Code", "").encode())
    def alerts(self): return agent.Memory(os.getenv("MEMORY_FILE", ROOT / "memory.json")).d["alerts"]
    def reply(self):
        """Did you open it? The answer is kept for the agent's next wake."""
        if not self.member(): self.close_connection = True; return self.out(403, {"error": "Family code needed"})
        try:
            n = int(self.headers.get("Content-Length", 0)); assert 0 < n < 500
            d = json.loads(self.rfile.read(n)); i, o = d["id"], d["opened"]; assert type(o) is bool and type(i) is int and any(a["id"] == i and a["verdict"] == "danger" for a in self.alerts())
        except (AssertionError, KeyError, TypeError, ValueError): self.close_connection = True; return self.out(400, {"error": "bad request"})
        with LOCK:
            r = agent.load_replies(REPLIES); r[str(i)] = {"opened": o, "t": time.time()}; t = REPLIES.with_suffix(".tmp"); t.write_text(json.dumps(r)); t.replace(REPLIES)
        self.out(200, r[str(i)])
    def do_POST(self):
        if urlparse(self.path).path == "/reply": return self.reply()
        if urlparse(self.path).path != "/check": return self.out(404, {"error": "not found"})
        try: n = int(self.headers.get("Content-Length", 0))
        except ValueError: n = 0
        if not 0 < n <= MAX: self.close_connection = True; return self.out(413, {"error": "The file is empty or larger than 60 MB."})
        if not BUSY.acquire(timeout=20): return self.out(503, {"error": "Busy. Try again in a minute."})
        try: self.out(200, check(self.rfile.read(n)))
        finally: BUSY.release()
    def log_message(self, *a): pass

if __name__ == "__main__": ThreadingHTTPServer(("0.0.0.0", int(os.getenv("PORT", 8080))), H).serve_forever()
