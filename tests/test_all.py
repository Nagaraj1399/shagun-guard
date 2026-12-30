import io, os, pathlib, sys, tempfile, unittest, zipfile
os.environ["SHAGUN_HOME"] = tempfile.mkdtemp()
R = pathlib.Path(__file__).parents[1]; sys.path.insert(0, str(R))
from shagun import agent, axml, words
from shagun.inspect import inspect
def apk(*perms, extra=()):
    b = io.BytesIO(); z = zipfile.ZipFile(b, "w")
    z.writestr("AndroidManifest.xml", axml.write(("manifest", {"package": "a.b"}, [("uses-permission", {"name": "android.permission." + p}, []) for p in perms] + [("application", {"label": "x"}, [])])))
    for n, d in extra: z.writestr(n, d)
    z.close(); return b.getvalue()
class T(unittest.TestCase):
    def test_demo_apk(self):
        r = inspect((R / "demo/Wedding_Invitation.apk").read_bytes()); self.assertEqual((r["verdict"], r["label"]), ("danger", "Wedding Invitation")); self.assertEqual(r["signs"], ["contacts", "notif", "sms"])
    def test_agent_changes_its_mind(self):
        m = agent.Memory(); a = agent.consider(m, (R / "demo/Invitation_Viewer.apk").read_bytes(), "v.apk", "Appa"); self.assertEqual(a[0]["verdict"], "caution")
        b = agent.consider(m, (R / "demo/Wedding_Invitation.apk").read_bytes(), "w.apk", "Athai"); self.assertEqual([(x["file"], x["why"], x["verdict"]) for x in b], [("w.apk", "new", "danger"), ("v.apk", "changed", "danger")])
    def test_agent_knows_a_bad_maker(self):
        m = agent.Memory(); [agent.consider(m, (R / "demo" / f).read_bytes(), f, "x") for f in ("Wedding_Invitation.apk",)]; a = agent.consider(m, (R / "demo/Invitation_Viewer.apk").read_bytes(), "v", "y"); self.assertEqual((a[0]["why"], a[0]["verdict"]), ("maker", "danger"))
    def test_wake_reads_box_once_and_retries_failures(self):
        class B:
            fail = True; sent = []
            def new_files(s, done): return [x for x in ({"id": "1", "name": "a.png"}, {"id": "2", "name": "b.apk"}) if x["id"] not in done]
            def read(s, i):
                if i == "2" and s.fail: raise OSError
                return (R / "demo" / ("real_card.png" if i == "1" else "Wedding_Invitation.apk")).read_bytes()
            def answer(s, a): s.sent.append(a["verdict"])
        b, m = B(), agent.Memory(); self.assertEqual(agent.wake(b, m), 1); b.fail = False; self.assertEqual(agent.wake(b, m), 1); self.assertEqual(agent.wake(b, m), 0); self.assertEqual(b.sent, ["calm", "danger"])
    def test_box_talks_to_a_fake_gateway(self):
        import http.server, json, os, threading; from shagun.box import Box; got = {}
        class G(http.server.BaseHTTPRequestHandler):
            def r(s, b): s.send_response(200); s.send_header("Content-Length", str(len(b))); s.end_headers(); s.wfile.write(b)
            def do_GET(s):
                assert s.path.startswith("/2.0/"), s.path
                s.r(b"hello" if s.path.endswith("/content") else json.dumps({"total_count": 1, "entries": [{"type": "file", "id": "7", "name": "x.apk", "size": 5}] if "/folders/5/" in s.path else [{"type": "folder", "id": "5", "name": "Appa"}]}).encode())
            def do_POST(s): got["b"] = s.rfile.read(int(s.headers["Content-Length"])); got["auth"] = s.headers.get("Authorization"); s.r(b"{}")
            def log_message(s, *a): pass
        h = http.server.HTTPServer(("127.0.0.1", 0), G); threading.Thread(target=h.serve_forever, daemon=True).start(); os.environ.update(BOX_INBOX="1", BOX_ANSWERS="2")
        x = Box(f"http://127.0.0.1:{h.server_port}"); self.assertEqual([(f["id"], f["who"]) for f in x.new_files(set())], [("7", "Appa")]); self.assertEqual(x.folder("1", "Appa"), "5"); self.assertEqual(x.read("7"), b"hello")
        x.answer(agent.consider(agent.Memory(), (R / "demo/Wedding_Invitation.apk").read_bytes(), "w.apk", "a")[0]); self.assertLess(got["b"].index(b"attributes"), got["b"].index(b"filename")); self.assertIsNone(got["auth"]); h.shutdown()
    def test_real_picture(self): self.assertEqual(inspect((R / "demo/real_card.png").read_bytes())["verdict"], "calm")
    def test_plain_app_is_never_calm(self): self.assertEqual(inspect(apk("INTERNET"))["verdict"], "caution")
    def test_dropper(self): self.assertIn("install", inspect(apk("INTERNET", extra=[("assets/x.apk", b"x")]))["signs"])
    def test_telegram(self): self.assertIn("telegram", inspect(apk(extra=[("classes.dex", b"..https://api.telegram.org/bot1..")]))["signs"])
    def test_apk_inside_zip(self):
        b = io.BytesIO(); z = zipfile.ZipFile(b, "w"); z.writestr("card.apk", apk("READ_SMS")); z.close(); self.assertEqual(inspect(b.getvalue())["verdict"], "danger")
    def test_broken_manifest_is_danger(self):
        b = io.BytesIO(); z = zipfile.ZipFile(b, "w"); z.writestr("AndroidManifest.xml", b"\x03\0\x08\0junkjunkjunk"); z.close(); self.assertEqual(inspect(b.getvalue())["signs"], ["hidden"])
    def test_cut_off_apk_is_danger(self): self.assertEqual(inspect(apk("INTERNET")[:300])["verdict"], "danger")
    def test_pdf(self): self.assertEqual([inspect(x)["verdict"] for x in (b"%PDF-1.4 hi", b"%PDF-1.4 /OpenAction /JavaScript", b"%PDF-1.4 /URI (http://x)")], ["calm", "caution", "caution"])
    def test_every_language_has_every_phrase(self): self.assertEqual(len({frozenset(t) for t in words.T.values()}), 1)
    def test_drill_all_pass(self): self.assertEqual([(x["key"], x["ok"], x["warned"]) for x in agent.drill()], [("back", True, ["Appa"]), ("other", True, []), ("honest", True, []), ("talk", True, []), ("photo", True, [])])
    def test_card_words_need_not_catch_other_words(self): self.assertEqual([agent.poses({"kind": "apk", "name": n}) for n in ("Shaadi_Card.apk", "திருமணம்.apk", "Discard.apk", "Notes.apk", "Cardio.apk")], [True, True, False, False, False])
    def test_stays_with_the_person(self):
        class B:
            sent = []
            def answer(s, a): s.sent.append(a["verdict"])
        b, m = B(), agent.Memory(); i = agent.consider(m, (R / "demo/Wedding_Invitation.apk").read_bytes(), "w.apk", "Amma")[0]; t = i["t"]; yes = {"1": {"opened": True, "t": t}}
        for now, r in ((t + 9, {}), (t + 9, yes), (t + 99, yes), (t + 90000, yes), (t + 99999, yes)): agent.follow_up(b, m, r, now)
        self.assertEqual(b.sent, ["opened", "checkin"])
        b.sent.clear(); m.d["told"] = []; [agent.follow_up(b, m, {}, t + x) for x in (90000, 99999)]; self.assertEqual(b.sent, ["remind"])
        b.sent.clear(); m.d["told"] = []; agent.follow_up(b, m, {"1": {"opened": False, "t": t}}, t + 99999); self.assertEqual(b.sent, [])
    def test_reply_needs_the_family_code(self):
        import json, os, tempfile, threading, urllib.error, urllib.request, http.server, importlib; d = tempfile.mkdtemp()
        os.environ.update(FAMILY_CODE="test-code-1", MEMORY_FILE=d + "/m.json", REPLY_FILE=d + "/r.json", SEEN_FILE=d + "/s.json"); import server; importlib.reload(server)
        m = agent.Memory(d + "/m.json"); agent.consider(m, (R / "demo/Wedding_Invitation.apk").read_bytes(), "w.apk", "Amma"); m.save()
        h = http.server.ThreadingHTTPServer(("127.0.0.1", 0), server.H); threading.Thread(target=h.serve_forever, daemon=True).start()
        def call(path, body=None, code=""):
            try: r = urllib.request.urlopen(urllib.request.Request(f"http://127.0.0.1:{h.server_port}{path}", body, {"X-Family-Code": code})); return r.status, json.load(r)
            except urllib.error.HTTPError as e: return e.code, None
        ok = b'{"id": 1, "opened": true}'
        self.assertEqual([call("/reply", ok)[0], call("/family")[0], call("/reply", b'{"id": 9, "opened": true}', "test-code-1")[0], call("/reply", b"[]", "test-code-1")[0], call("/reply", ok, "test-code-1")[0]], [403, 403, 400, 400, 200])
        self.assertTrue(call("/family", code="test-code-1")[1][0]["reply"]["opened"]); h.shutdown()
unittest.main()
