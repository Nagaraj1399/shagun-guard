"""Finds who signed an APK: the SHA-256 of the signing certificate. Same signer = same maker."""
import hashlib, io, re, struct, zipfile

def _lv(b):  # length-prefixed value
    n = struct.unpack_from("<I", b)[0]; return b[4:4 + n], b[4 + n:]

def _der(b, o):
    n = b[o + 1]; h = 2
    if n & 0x80: k = n & 0x7F; n = int.from_bytes(b[o + 2:o + 2 + k], "big"); h += k
    return b[o], o + h, o + h + n  # tag, start, end

def _from_block(d):
    e = d.rfind(b"PK\x05\x06")
    if e < 0: return None
    cd = struct.unpack_from("<I", d, e + 16)[0]
    if cd < 32 or d[cd - 16:cd] != b"APK Sig Block 42": return None
    size = struct.unpack_from("<Q", d, cd - 24)[0]; o, end = cd - size, cd - 24
    while o + 12 <= end:
        n, i = struct.unpack_from("<QI", d, o)
        if i in (0x7109871A, 0xF05368C0):  # scheme v2, v3
            signer = _lv(_lv(d[o + 12:o + 8 + n])[0])[0]; signed = _lv(signer)[0]
            _, rest = _lv(signed); return _lv(_lv(rest)[0])[0]
        o += 8 + n
    return None

def _from_v1(d):
    z = zipfile.ZipFile(io.BytesIO(d))
    n = next((x for x in z.namelist() if re.fullmatch(r"META-INF/[^/]+\.(RSA|DSA|EC)", x)), None)
    if not n or z.getinfo(n).file_size > 1_000_000: return None
    b = z.read(n); _, o, _ = _der(b, 0); _, _, o = _der(b, o); _, o, _ = _der(b, o); _, o, end = _der(b, o)
    while o < end:
        t, s, e = _der(b, o)
        if t == 0xA0: _, _, ce = _der(b, s); return b[s:ce]
        o = e
    return None

def fingerprint(data):
    for f in (_from_block, _from_v1):
        try: c = f(data)
        except Exception: c = None
        if c: return hashlib.sha256(c).hexdigest()
    return ""
