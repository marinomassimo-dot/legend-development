import sys, json, subprocess, hashlib
from multiprocessing import Pool
job = sys.argv[1]
J = json.load(open(job + "/ref/targets.json"))
genes, exons = J["genes"], J["exons"]
W = genes["WWOX"].encode()
C = bytes.maketrans(b"ACGT", b"TGCA")
rc = lambda s: s.translate(C)[::-1]
# probe set (21-mers, both strands)
probe = set()
for s in genes.values():
    b = s.encode()
    for x in (b, rc(b)):
        for i in range(len(x) - 20): probe.add(x[i:i+21])
# 31-mer -> gene ids (both strands)
names = list(genes)
K = {}
for gi, g in enumerate(names):
    b = genes[g].encode()
    for i in range(len(b) - 30):
        km = b[i:i+31]
        for x in (km, rc(km)):
            K.setdefault(x, set()).add(gi)
both = lambda ks: {x for k in ks for x in (k, rc(k))}
start2 = exons[1][0]
EX1 = both(W[i:i+31] for i in range(0, start2 - 30))
EX29 = both(W[i:i+31] for i in range(start2, len(W) - 30))
JN = {f"E{n}-E{n+1}": both(W[s:s+24] for s in range(exons[n][0] - 16, exons[n][0] - 7)) for n in range(1, 9)}
g20 = b"CATGGCAGCGCTGCGCTACG"
c = W.index(g20) + 17           # cut: between transcript positions c-1 and c (0-based)
MUT = W[:c] + b"T" + W[c:]
REF = both(W[s:s+24] for s in range(c - 16, c - 7))
EDT = both(MUT[s:s+24] for s in range(c - 15, c - 7))
assert not (REF & EDT)
LEFT, RIGHT = W[c-20:c-8], W[c+8:c+20]
def has(r, ks, k):
    for i in range(len(r) - k + 1):
        if r[i:i+k] in ks: return True
    return False
def run(acc):
    path = f"{job}/sra/{acc}.fastq.gz"
    p = subprocess.Popen(["zcat", path], stdout=subprocess.PIPE, bufsize=1 << 22)
    total = 0; lengths = {}
    gene = [0] * len(names); wc = {"exon1": 0, "exons2_9": 0, "any": 0}
    jn = dict.fromkeys(JN, 0); al = {"ref": 0, "insT": 0, "both": 0}
    between = {}; noright = {}
    out = p.stdout
    while True:
        h = out.readline()
        if not h: break
        r = out.readline().rstrip(); out.readline(); out.readline()
        total += 1; L = len(r); lengths[L] = lengths.get(L, 0) + 1
        if not (r[0:21] in probe or r[11:32] in probe or r[22:43] in probe or r[33:54] in probe
                or r[44:65] in probe or r[55:76] in probe or r[-21:] in probe): continue
        hit = set()
        for i in range(L - 30):
            v = K.get(r[i:i+31])
            if v: hit |= v
        for gi in hit: gene[gi] += 1
        wi = names.index("WWOX")
        if wi in hit:
            wc["any"] += 1
            if has(r, EX1, 31): wc["exon1"] += 1
            if has(r, EX29, 31): wc["exons2_9"] += 1
        for name, ks in JN.items():
            if has(r, ks, 24): jn[name] += 1
        a, b = has(r, REF, 24), has(r, EDT, 24)
        if a and b: al["both"] += 1
        elif a: al["ref"] += 1
        elif b: al["insT"] += 1
        for x in (r, rc(r)):
            i = x.find(LEFT)
            if i >= 0:
                j = x.find(RIGHT, i + 12)
                if j >= 0:
                    seg = x[i+12:j].decode(); between[seg] = between.get(seg, 0) + 1
                elif len(x) - (i + 12) >= 40:
                    tail = x[i+12:i+52].decode(); noright[tail] = noright.get(tail, 0) + 1
                break
    p.wait(); assert p.returncode == 0, acc
    md5 = hashlib.md5()
    with open(path, "rb") as f:
        for blk in iter(lambda: f.read(1 << 22), b""): md5.update(blk)
    return acc, {"total": total, "lengths": lengths, "md5": md5.hexdigest(), "gene": dict(zip(names, gene)),
                 "wwox": wc, "junctions": jn, "alleles": al, "between": between, "noright": noright,
                 "ref_between": W[c-8:c+8].decode()}
if __name__ == "__main__":
    runs = [f"SRR124535{n}" for n in (40, 41, 42, 43, 44, 45)]
    with Pool(4) as pool: res = dict(pool.map(run, runs, chunksize=1))
    json.dump(res, open(job + "/out/counts.json", "w"), indent=1)
    print("done")
