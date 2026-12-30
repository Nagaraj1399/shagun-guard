"""Reads and writes Android's binary XML (AndroidManifest.xml inside an APK). Standard library only."""
import struct
RES = {0x01010001: "label", 0x01010003: "name", 0x01010006: "permission"}

def _pool(b, o):
    _, hs, size, n, _, flags, start, _ = struct.unpack_from("<HHIIIIII", b, o)
    if n > 200_000: raise ValueError("too many strings")
    out = []
    for i in range(n):
        p = o + start + struct.unpack_from("<I", b, o + hs + 4 * i)[0]
        if flags & 0x100:  # UTF-8: character count, byte count, bytes
            p += 2 if b[p] & 0x80 else 1
            ln = b[p]; p += 1
            if ln & 0x80: ln = (ln & 0x7F) << 8 | b[p]; p += 1
            out.append(b[p:p + ln].decode("utf-8", "replace"))
        else:
            ln = struct.unpack_from("<H", b, p)[0]; p += 2
            if ln & 0x8000: ln = (ln & 0x7FFF) << 16 | struct.unpack_from("<H", b, p)[0]; p += 2
            out.append(b[p:p + 2 * ln].decode("utf-16-le", "replace"))
    return out

def parse(b):
    """Returns [(tag, {attribute: value})] in document order."""
    _, hs, total = struct.unpack_from("<HHI", b, 0)
    strings, ids, out, o = [], [], [], hs
    while o + 8 <= min(total, len(b)):
        kind, h, size = struct.unpack_from("<HHI", b, o)
        if size < 8: raise ValueError("bad chunk")
        if kind == 1 and not strings: strings = _pool(b, o)
        elif kind == 0x180: ids = struct.unpack_from(f"<{(size - h) // 4}I", b, o + h)
        elif kind == 0x102:
            _, name, start, step, count = struct.unpack_from("<IIHHH", b, o + h)
            attrs = {}
            for i in range(count):
                _, an, raw, _, _, dt, data = struct.unpack_from("<IIIHBBI", b, o + h + start + i * step)
                key = RES.get(ids[an]) if an < len(ids) else None
                attrs[key or strings[an]] = strings[data] if dt == 3 else strings[raw] if raw != 0xFFFFFFFF else data
            out.append((strings[name], attrs))
        o += size
    if not out: raise ValueError("no elements")
    return out

def write(tree):
    """tree = (tag, {attribute: text}, [children]). Used only to build the harmless demo files."""
    back = {v: k for k, v in RES.items()}; names, seen = [], set()
    def walk(t):
        for k, v in t[1].items():
            if k in back and k not in seen: seen.add(k); names.append(k)
        for c in t[2]: walk(c)
    walk(tree); s = list(names)
    ANDROID = "http://schemas.android.com/apk/res/android"
    def ix(x):
        if x not in s: s.append(x)
        return s.index(x)
    body = b""; ns = ix(ANDROID); pre = ix("android"); NO = 0xFFFFFFFF
    body += struct.pack("<HHIIIII", 0x100, 16, 24, 1, NO, pre, ns)
    def emit(t):
        nonlocal body
        at = b"".join(struct.pack("<IIIHBBI", ns if k in back else NO, ix(k), ix(v), 8, 0, 3, ix(v)) for k, v in t[1].items())
        body += struct.pack("<HHIIIIIHHHHHH", 0x102, 16, 36 + len(at), 1, NO, NO, ix(t[0]), 20, 20, len(t[1]), 0, 0, 0) + at
        for c in t[2]: emit(c)
        body += struct.pack("<HHIIIII", 0x103, 16, 24, 1, NO, NO, ix(t[0]))
    emit(tree)
    body += struct.pack("<HHIIIII", 0x101, 16, 24, 1, NO, pre, ns)
    data, off = b"", []
    for x in s: off.append(len(data)); e = x.encode("utf-16-le"); data += struct.pack("<H", len(e) // 2) + e + b"\0\0"
    data += b"\0" * (-len(data) % 4); start = 28 + 4 * len(s)
    pool = struct.pack("<HHIIIIII", 1, 28, start + len(data), len(s), 0, 0, start, 0) + struct.pack(f"<{len(s)}I", *off) + data
    rmap = struct.pack("<HHI", 0x180, 8, 8 + 4 * len(names)) + b"".join(struct.pack("<I", back[n]) for n in names)
    return struct.pack("<HHI", 3, 8, 8 + len(pool) + len(rmap) + len(body)) + pool + rmap + body
