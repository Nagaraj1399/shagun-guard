"""Run on the Sprite: python3 install.py BOX_INBOX_ID BOX_ANSWERS_ID
Copies this version over the running one, restarts the web service, then proves the whole loop on the live Box folder with the harmless samples."""
import json, os, pathlib, re, secrets, shutil, subprocess, sys, time, urllib.request
HERE = pathlib.Path(__file__).resolve().parent; HOME = pathlib.Path.home(); APP = HOME / "shagun-guard"; DATA = HOME / ".shagun"
def run(*a): return subprocess.run(a, capture_output=True, text=True)
def live():
    try: return b'id="stage"' in urllib.request.urlopen("http://127.0.0.1:8080/", timeout=5).read()
    except OSError: return False
def wait(): return any(live() or time.sleep(1) for _ in range(12))

DATA.mkdir(mode=0o700, exist_ok=True); f = DATA / "settings"; old = dict(x.split("=", 1) for x in f.read_text().splitlines() if "=" in x) if f.exists() else {}
old.update(BOX_INBOX=str(int(sys.argv[1])), BOX_ANSWERS=str(int(sys.argv[2])), MEMORY_FILE=str(DATA / "memory.json"), REPLY_FILE=str(DATA / "replies.json"), SEEN_FILE=str(DATA / "seen.json"))
old.setdefault("FAMILY_CODE", secrets.token_urlsafe(9)); f.write_text("".join(f"{k}={v}\n" for k, v in old.items())); f.chmod(0o600)

services = run("sprite-env", "services", "list").stdout; names = list(dict.fromkeys(re.findall(r'"name":\s*"([^"]+)"', services)))
dirs = {APP} | {pathlib.Path(m).parent for m in re.findall(r'"([^"]*/server\.py)"', services)} | {pathlib.Path(m) for m in re.findall(r'"dir":\s*"([^"]*shagun[^"]*)"', services)}
for d in dirs:
    if d.resolve() != HERE: run('bash', '-c', f'sudo -n chown -R $(id -u):$(id -g) "{d}"'); shutil.copytree(HERE, d, dirs_exist_ok=True)
for n in names: run("sprite-env", "services", "restart", n)
if not wait(): run("pkill", "-f", "server.py")  # the service manager starts it again
if not wait():
    for n in names: run("sprite-env", "services", "delete", n)
    print(run("sprite-env", "services", "create", "web", "--cmd", "python3", "--args", str(APP / "server.py"), "--dir", str(APP), "--http-port", "8080", "--no-stream").stderr)
print("1. New page live:", "yes" if wait() else "NO. Services said: " + services[:600])

sys.path.insert(0, str(APP)); os.chdir(APP)
from shagun import agent; from shagun.box import Box
box = Box(); m = agent.Memory(os.environ["MEMORY_FILE"]); print("2. Box connected: yes")
for person, name in (("Appa", "Invitation_Viewer.apk"), ("Athai", "Wedding_Invitation.apk")):
    folder = box.folder(os.environ["BOX_INBOX"], person)
    if name not in [x["name"] for x in box._items(folder)]: box.put(folder, name, (APP / "demo" / name).read_bytes())
    agent.wake(box, m, agent.load_replies(os.environ["REPLY_FILE"]))
print("3. Warnings:", ", ".join(f"{a['from']}: {a['verdict']} ({a['why']})" for a in m.d["alerts"]))
print("4. Files in the answers folder:", sum(1 for _ in box._items(os.environ["BOX_ANSWERS"])))
print("5. Drill:", sum(x["ok"] for x in agent.drill()), "of 5")
print("Family page: add  /#family=" + os.environ["FAMILY_CODE"] + "  to the site address. Keep this code private.")
