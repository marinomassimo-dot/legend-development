import struct, sys, collections
# Minimal read-only OLE2 + BIFF8 reader (stdlib only) to inspect MitoCarta3.0 .xls. Untrusted data: bytes only, no code executed.
path = sys.argv[1]
b = open(path, "rb").read()
assert b[:8] == bytes.fromhex("d0cf11e0a1b11ae1")
ssz = 1 << struct.unpack_from("<H", b, 30)[0]
msz = 1 << struct.unpack_from("<H", b, 32)[0]
nfat = struct.unpack_from("<I", b, 44)[0]
dir0 = struct.unpack_from("<I", b, 48)[0]
cutoff = struct.unpack_from("<I", b, 56)[0]
minifat0 = struct.unpack_from("<I", b, 60)[0]
difat0 = struct.unpack_from("<I", b, 68)[0]
ndifat = struct.unpack_from("<I", b, 72)[0]
sect = lambda n: b[512 + n * ssz: 512 + (n + 1) * ssz] if ssz == 512 else b[ssz + n * ssz: ssz + (n + 1) * ssz]
difat = list(struct.unpack_from("<109I", b, 76))
s = difat0
for _ in range(ndifat):
    d = sect(s)
    ent = struct.unpack("<%dI" % (ssz // 4), d)
    difat += list(ent[:-1]); s = ent[-1]
fat = []
for f in difat[:nfat]:
    fat += list(struct.unpack("<%dI" % (ssz // 4), sect(f)))
def chain(start):
    out = []; s = start
    while s < 0xFFFFFFFA:
        out.append(s); s = fat[s]
    return out
dirdata = b"".join(sect(n) for n in chain(dir0))
wb = None
for i in range(0, len(dirdata), 128):
    e = dirdata[i:i + 128]
    nl = struct.unpack_from("<H", e, 64)[0]
    name = e[:max(nl - 2, 0)].decode("utf-16-le", "replace")
    if name in ("Workbook", "Book"):
        start = struct.unpack_from("<I", e, 116)[0]; size = struct.unpack_from("<I", e, 120)[0]
        assert size >= cutoff
        wb = b"".join(sect(n) for n in chain(start))[:size]
print("workbook bytes", len(wb))
# records
recs = []; p = 0
while p + 4 <= len(wb):
    t, l = struct.unpack_from("<HH", wb, p); recs.append((t, p, wb[p + 4:p + 4 + l])); p += 4 + l
sheets = []
sst_segments = None
for idx, (t, off, data) in enumerate(recs):
    if t == 0x0085:
        pos, flags, nlen, opt = struct.unpack_from("<IHBB", data, 0)
        nm = data[8:8 + nlen * (2 if opt & 1 else 1)].decode("utf-16-le" if opt & 1 else "latin1")
        sheets.append((nm, pos))
    if t == 0x00FC:
        segs = [data[8:]]; j = idx + 1
        while j < len(recs) and recs[j][0] == 0x003C:
            segs.append(recs[j][2]); j += 1
        sst_segments = segs
print("sheets", sheets)
# SST parse with CONTINUE awareness
class R:
    def __init__(s, segs): s.segs = segs; s.i = 0; s.o = 0
    def left(s): return len(s.segs[s.i]) - s.o
    def adv(s):
        s.i += 1; s.o = 0
    def take(s, n):
        out = b""
        while n > 0:
            if s.left() == 0: s.adv()
            k = min(n, s.left()); out += s.segs[s.i][s.o:s.o + k]; s.o += k; n -= k
        return out
r = R(sst_segments); strings = []
total_unique = None
while True:
    if r.i >= len(r.segs) or (r.i == len(r.segs) - 1 and r.left() == 0): break
    if r.left() == 0: r.adv()
    cch = struct.unpack("<H", r.take(2))[0]; fl = r.take(1)[0]
    crun = struct.unpack("<H", r.take(2))[0] if fl & 8 else 0
    cext = struct.unpack("<I", r.take(4))[0] if fl & 4 else 0
    hi = fl & 1; chars = b""; remaining = cch
    while remaining > 0:
        if r.left() == 0:
            r.adv(); hi = r.take(1)[0] & 1
        bw = 2 if hi else 1
        k = min(remaining, r.left() // bw)
        chars += r.take(k * bw); remaining -= k
        if remaining and r.left() == 0:
            continue
    strings.append(chars.decode("utf-16-le" if hi else "latin1", "replace"))
    if crun: r.take(4 * crun)
    if cext: r.take(cext)
print("sst strings", len(strings))
# cells per sheet
def cells(start_off):
    cc = {}
    started = False; depth = 0
    for t, off, data in recs:
        if off < start_off: continue
        if t == 0x0809:
            depth += 1
            if depth > 1: pass
        if t == 0x00FD:
            row, col, xf, isst = struct.unpack_from("<HHHI", data, 0); cc[(row, col)] = strings[isst]
        if t == 0x0203:
            row, col, xf = struct.unpack_from("<HHH", data, 0); cc[(row, col)] = struct.unpack_from("<d", data, 6)[0]
        if t == 0x000A and off > start_off: break
    return cc
want = sys.argv[2:]
for nm, pos in sheets:
    cc = cells(pos)
    nrow = max((k[0] for k in cc), default=-1) + 1
    print(f"== sheet '{nm}' offset {pos}: {len(cc)} cells, {nrow} rows")
    # header = first row that has many string cells
    hdr_row = min((k[0] for k in cc), default=0)
    for rr in range(hdr_row, hdr_row + 3):
        print("  row", rr, [cc.get((rr, c)) for c in range(0, 8)])
    sym_cols = [k for k, v in cc.items() if isinstance(v, str) and v in want]
    for k in sorted(sym_cols):
        rowvals = [cc.get((k[0], c)) for c in range(0, 12)]
        print("  HIT", k, rowvals)
