"""Recruit reads touching the WWOX locus from FASTQ files (exact 25-mer seeds)."""
import subprocess
import sys
import json
from multiprocessing import Pool

K = 25
COMP = str.maketrans("ACGTacgtN", "TGCAtgcaN")


def rc(s):
    return s.translate(COMP)[::-1]


def build_seeds(refdir):
    seq = open(refdir + "/locus.txt").read().strip()
    start = int(open(refdir + "/locus_coords.txt").read().split()[0])
    lk = json.load(open(refdir + "/../../wwox_lookup.json"))
    canon = [t for t in lk["Transcript"] if t["id"] == "ENST00000566780"][0]
    exons = sorted((e["start"] - start, e["end"] - start + 1) for e in canon["Exon"])
    seeds = set()
    up = seq.upper()
    # unmasked k-mers of the whole locus
    for i in range(len(seq) - K + 1):
        w = seq[i:i + K]
        if w.isupper() and "N" not in w:
            seeds.add(w)
    # every exon k-mer (masked or not), with 60 nt flanks
    for a, b in exons:
        for i in range(max(0, a - 60), b + 60 - K + 1):
            seeds.add(up[i:i + K])
    # spliced canonical junction k-mers
    cdna = "".join(up[a:b] for a, b in exons)
    for i in range(len(cdna) - K + 1):
        seeds.add(cdna[i:i + K])
    seeds |= {rc(s) for s in list(seeds)}
    return seeds


SEEDS = None


def one(args):
    run, path, out = args
    p = subprocess.Popen(["zcat", path], stdout=subprocess.PIPE, text=True, bufsize=1 << 20)
    n = kept = 0
    seeds = SEEDS
    with open(out, "w") as fh:
        it = p.stdout
        for _name in it:
            s = next(it).rstrip("\n")
            next(it)
            next(it)
            n += 1
            m = len(s)
            if m < K:
                continue
            h = m - K
            if (s[:K] in seeds or s[h:] in seeds or s[h // 2:h // 2 + K] in seeds
                    or s[h // 4:h // 4 + K] in seeds or s[3 * h // 4:3 * h // 4 + K] in seeds):
                fh.write(s + "\n")
                kept += 1
    if p.wait() != 0:
        raise RuntimeError("zcat failed on " + path)
    return run, n, kept


if __name__ == "__main__":
    base = sys.argv[1]
    SEEDS = build_seeds(base + "/ref")
    print("seeds", len(SEEDS), flush=True)
    runs = sys.argv[2:] or ["SRR124535%d" % i for i in (40, 41, 42, 43, 44, 45)]
    jobs = [(r, f"{base}/sra/{r}.fastq.gz", f"{base}/out/{r}.reads") for r in runs]
    with Pool(4) as pool:
        res = pool.map(one, jobs, chunksize=1)
    json.dump({r: {"total_reads": n, "recruited": k} for r, n, k in res},
              open(base + "/out/totals_%s.json" % runs[0], "w"), indent=1)
    print(res)
