"""Compares this checker with androguard on a folder of APKs."""
import hashlib, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parents[1]))
from androguard.core.apk import APK
from shagun import agent, inspect as I
from shagun.signer import fingerprint
apps = {hashlib.sha256(b).hexdigest(): (f.name, b) for f in pathlib.Path(sys.argv[1]).rglob("*.apk") for b in [f.read_bytes()]}
m = agent.Memory(); same = calm = linked = 0
for name, b in apps.values():
    linked += sum(a["why"] != "new" for a in agent.consider(m, b, name, "")); r = m.d["files"][-1]; k = APK(b, raw=True)
    want = {I.PERMS[p] for p in (x.split(".")[-1] for x in k.get_permissions()) if p in I.PERMS}
    if any(n.lower().endswith(".apk") for n in k.get_files()): want.add("install")
    certs = {hashlib.sha256(c).hexdigest() for c in (k.get_certificates_der_v3() or []) + (k.get_certificates_der_v2() or []) + ([k.get_certificate_der(k.get_signature_name())] if k.get_signature_name() else [])}
    ok = want == set(r["signs"]) & set(I.PERMS.values()) and k.get_package() == r["package"] and (fingerprint(b) in certs if certs else not fingerprint(b))
    same += ok; calm += r["verdict"] == "calm"; print("same" if ok else "DIFFERENT", r["verdict"], name)
linked += sum(a["why"] != "new" for a in agent.consider(m, (pathlib.Path(__file__).parents[1] / "demo/Wedding_Invitation.apk").read_bytes(), "Wedding_Invitation.apk", ""))
print(f"{same} of {len(apps)} same as androguard, {calm} called ordinary, {linked} wrongly linked")
