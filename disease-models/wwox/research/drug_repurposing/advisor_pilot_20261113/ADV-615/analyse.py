"""Place recruited reads on the canonical WWOX cDNA and on the locus; count exon depth,
junctions, unspliced boundaries, intronic reads, novel joins and alleles at the cut site."""
import json
import sys
from collections import Counter, defaultdict
from multiprocessing import Pool

from recruit import rc

K = 17
MAXMM = 3
ANCHOR = 8
SPLIT_ANCHOR = 12


class Ref:
    def __init__(self, seq):
        self.s = seq
        self.idx = defaultdict(list)
        for i in range(len(seq) - K + 1):
            w = seq[i:i + K]
            lst = self.idx[w]
            if len(lst) <= 20:
                lst.append(i)

    def offsets(self, read, positions):
        out = set()
        for p in positions:
            hits = self.idx.get(read[p:p + K])
            if hits and len(hits) <= 20:
                out.update(h - p for h in hits)
        return out

    def full(self, read):
        """best ungapped end-to-end placement: (mismatches, offset) or None"""
        n = len(read)
        best = None
        for off in self.offsets(read, range(0, n - K + 1, 8)):
            if off < 0 or off + n > len(self.s):
                continue
            mm = 0
            for a, b in zip(read, self.s[off:off + n]):
                if a != b:
                    mm += 1
                    if mm > MAXMM:
                        break
            if mm <= MAXMM and (best is None or (mm, off) < best):
                best = (mm, off)
        return best


def init(base):
    global CDNA, GEN, EXONS, CUM, START, UNMASKED
    raw = open(base + "/ref/locus.txt").read().strip()
    START = int(open(base + "/ref/locus_coords.txt").read().split()[0])
    lk = json.load(open(base + "/../wwox_lookup.json"))
    canon = [t for t in lk["Transcript"] if t["id"] == "ENST00000566780"][0]
    EXONS = sorted((e["start"] - START, e["end"] - START + 1) for e in canon["Exon"])
    up = raw.upper()
    UNMASKED = bytes(c.isupper() for c in raw)
    GEN = Ref(up)
    CDNA = Ref("".join(up[a:b] for a, b in EXONS))
    CUM = [0]
    for a, b in EXONS:
        CUM.append(CUM[-1] + b - a)


def c2g(pos):
    """cDNA position -> (exon index, locus position)"""
    for i in range(len(EXONS)):
        if CUM[i] <= pos < CUM[i + 1]:
            return i, EXONS[i][0] + pos - CUM[i]
    raise ValueError(pos)


def exon_of(g):
    for i, (a, b) in enumerate(EXONS):
        if a <= g < b:
            return i
    return None


def split_place(read):
    """two-block placement on the locus; returns (mm, left_end_excl, right_start, breakpoint) candidates"""
    n = len(read)
    left = GEN.offsets(read, [0, 6, 12])
    right = GEN.offsets(read, [n - K, n - K - 6, n - K - 12])
    best = []
    for lo in left:
        for ro in right:
            d = ro - lo
            if d == 0 or d < -30 or d > 1_300_000 or lo < 0 or ro + n > len(GEN.s):
                continue
            # prefix mismatches on lo, suffix mismatches on ro, for every breakpoint
            pre = [0]
            for i in range(n):
                pre.append(pre[-1] + (read[i] != GEN.s[lo + i]))
                if pre[-1] > MAXMM + 3:
                    break
            suf = {n: 0}
            c = 0
            for i in range(n - 1, -1, -1):
                c += read[i] != GEN.s[ro + i]
                suf[i] = c
                if c > MAXMM + 3:
                    break
            ins = -d if d < 0 else 0
            for bp in range(SPLIT_ANCHOR, n - SPLIT_ANCHOR - ins + 1):
                if bp >= len(pre) or bp + ins not in suf:
                    continue
                mm = pre[bp] + suf[bp + ins]
                if mm > MAXMM:
                    continue
                donor = GEN.s[lo + bp:lo + bp + 2]
                acc = GEN.s[ro + bp - 2:ro + bp]
                canon = 0 if (d > 30 and donor in ("GT", "GC") and acc == "AG") else 1
                best.append((mm, canon, lo + bp, ro + bp + ins, bp))
    return min(best) if best else None


def analyse(args):
    base, run = args
    seqs = Counter(open(f"{base}/out/{run}.reads").read().split("\n"))
    seqs.pop("", None)
    depth = [0] * len(GEN.s)
    junc = Counter()          # (donor exon end, acceptor exon start) by exon index
    donor_side = Counter()    # reads crossing an exon 3' end: class
    acc_side = Counter()      # reads crossing an exon 5' start: class
    novel = Counter()         # non-canonical joins (locus coords, genomic)
    cls = Counter()
    intronic = Counter()
    ibins = Counter()         # (intron, 1 kb bin) -> reads

    def cover(a, b, m):
        for i in range(a, b):
            depth[i] += m

    # allele-aware placement, applied to every library: drop the inserted base of the edited allele
    # before placing, so that edited-allele reads count towards exon 1 like reference reads
    fix = Counter()
    for read, mult in seqs.items():
        for bad, good in (("GCTGCGCTTACGC", "GCTGCGCTACGC"), (rc("GCTGCGCTTACGC"), rc("GCTGCGCTACGC"))):
            if bad in read:
                read = read.replace(bad, good)
                break
        fix[read] += mult
    for read0, mult in fix.items():
        n = len(read0)
        if n < 40:
            cls["short"] += mult
            continue
        best = None
        for r in (read0, rc(read0)):
            for space, ref in (("c", CDNA), ("g", GEN)):
                hit = ref.full(r)
                if hit:
                    key = (hit[0], 0 if space == "c" else 1)
                    if best is None or key < best[0]:
                        best = (key, space, hit[1], r)
        if best:
            _, space, off, r = best
            if space == "c":
                i0, _g = c2g(off)
                i1, _g = c2g(off + n - 1)
                for i in range(i0, i1 + 1):
                    a = max(off, CUM[i])
                    b = min(off + n, CUM[i + 1])
                    ga = EXONS[i][0] + a - CUM[i]
                    cover(ga, ga + b - a, mult)
                    if i < i1:
                        if CUM[i + 1] - off >= ANCHOR and off + n - CUM[i + 1] >= ANCHOR:
                            junc[(i, i + 1)] += mult
                        if CUM[i + 1] - off >= SPLIT_ANCHOR and off + n - CUM[i + 1] >= SPLIT_ANCHOR:
                            donor_side[(i, "next_exon")] += mult
                            acc_side[(i + 1, "previous_exon")] += mult
                cls["spliced" if i1 > i0 else "exonic"] += mult
            else:
                cover(off, off + n, mult)
                touched = [i for i, (a, b) in enumerate(EXONS) if off < b and off + n > a]
                if not touched:
                    if sum(UNMASKED[off:off + n]) >= n * 0.8:
                        intronic[sum(1 for a, b in EXONS if b <= off)] += mult
                        cls["intronic"] += mult
                        ibins[(sum(1 for a, b in EXONS if b <= off), (off + START) // 1000)] += mult
                    else:
                        cls["locus_repeat"] += mult
                else:
                    unspl = False
                    for i in touched:
                        a, b = EXONS[i]
                        if off < a and a - off >= SPLIT_ANCHOR and off + n - a >= SPLIT_ANCHOR and i > 0:
                            acc_side[(i, "unspliced_intron")] += mult
                            unspl = True
                        if off + n > b and b - off >= SPLIT_ANCHOR and off + n - b >= SPLIT_ANCHOR and i < len(EXONS) - 1:
                            donor_side[(i, "unspliced_intron")] += mult
                            unspl = True
                    cls["unspliced_boundary" if unspl else "exonic"] += mult
            continue
        # no contiguous placement: two blocks
        sp = None
        for r in (read0, rc(read0)):
            s = split_place(r)
            if s and (sp is None or s[:2] < sp[0][:2]):
                sp = (s, r)
        if sp:
            (mm, noncanon, lend, rstart, bp), r = sp
            d = rstart - lend
            ie = exon_of(lend - 1)
            je = exon_of(rstart)
            if ie is None and je is None:
                cls["split_intronic"] += mult
                continue
            if -30 <= d <= 30:
                kind = "indel"
            else:
                kind = "join"
            novel[(kind, lend + START, rstart + START, -1 if ie is None else ie + 1,
                   -1 if je is None else je + 1, noncanon)] += mult
            cover(lend - bp, lend, mult)
            cover(rstart, rstart + n - bp - max(0, -d), mult)
            if kind == "join":
                if ie is not None and abs(EXONS[ie][1] - lend) <= 3:
                    donor_side[(ie, "other_exon" if je is not None else "other_site")] += mult
                if je is not None and abs(EXONS[je][0] - rstart) <= 3:
                    acc_side[(je, "other_exon" if ie is not None else "other_site")] += mult
            cls["split_" + kind] += mult
            continue
        # anchored on an exon 5' start but with an unplaced upstream part
        found = False
        for r in (read0, rc(read0)):
            for j in range(1, len(EXONS)):
                a = EXONS[j][0]
                p = r.find(GEN.s[a:a + SPLIT_ANCHOR + 4])
                if p >= SPLIT_ANCHOR:
                    tail = r[p:]
                    ref = CDNA.s[CUM[j]:CUM[j] + len(tail)]
                    if sum(x != y for x, y in zip(tail, ref)) <= 2:
                        acc_side[(j, "unexplained_upstream")] += mult
                        cls["unexplained_upstream"] += mult
                        found = True
                        break
            if found:
                break
        if not found:
            cls["unplaced"] += mult

    # exon depth over unmasked and all positions
    ex = []
    for i, (a, b) in enumerate(EXONS):
        um = [depth[p] for p in range(a, b) if UNMASKED[p]]
        ex.append({"exon": i + 1, "len": b - a, "unmasked": len(um),
                   "depth_all": sum(depth[a:b]) / (b - a),
                   "depth_unmasked": sum(um) / len(um) if um else None,
                   "bases_unmasked": sum(um)})
    intr = []
    for k in range(1, len(EXONS)):
        a, b = EXONS[k - 1][1], EXONS[k][0]
        um = sum(UNMASKED[a:b])
        intr.append({"intron": k, "len": b - a, "unmasked": um, "reads": intronic[k]})

    # alleles at the cut site: 40 nt following a left flank of exon 1
    # sequence printed in Table EV3 on the AAVS1 row (minus the CACCG overhang): the one present in WWOX exon 1
    guide = "CATGGCAGCGCTGCGCTACG"
    e1a, e1b = EXONS[0]
    exon1 = GEN.s[e1a:e1b]
    g_f, g_r = exon1.find(guide), exon1.find(rc(guide))
    if g_f >= 0:
        cut, strand = e1a + g_f + 17, "+"
    else:
        cut, strand = e1a + g_r + 3, "-"
    lf = GEN.s[cut - 24:cut - 10]
    alleles = Counter()
    for read0, mult in seqs.items():
        for r in (read0, rc(read0)):
            p = r.find(lf)
            if p >= 0 and len(r) >= p + 14 + 30:
                alleles[r[p + 14:p + 44]] += mult
                break
    return {
        "run": run, "classes": dict(cls), "exons": ex, "introns": intr,
        "junctions": {f"E{i+1}-E{j+1}": c for (i, j), c in sorted(junc.items())},
        "donor_side": {f"E{i+1}:{k}": c for (i, k), c in sorted(donor_side.items())},
        "acceptor_side": {f"E{i+1}:{k}": c for (i, k), c in sorted(acc_side.items())},
        "intron_bins": [[i, b, c] for (i, b), c in sorted(ibins.items())],
        "novel": [list(k) + [c] for k, c in novel.most_common(60)],
        "cut_site": {"guide_strand": strand, "cut_genomic": cut + START,
                     "exon1_end_genomic": e1b - 1 + START,
                     "reference": GEN.s[cut - 10:cut + 20], "top": alleles.most_common(8),
                     "total": sum(alleles.values())},
    }


if __name__ == "__main__":
    base = sys.argv[1]
    init(base)
    runs = sys.argv[2:] or ["SRR124535%d" % i for i in (40, 41, 42, 43, 44, 45)]
    with Pool(4) as pool:  # fork: workers inherit the index
        res = pool.map(analyse, [(base, r) for r in runs], chunksize=1)
    json.dump(res, open(base + ("/out/result_%s.json" % runs[0] if len(runs) == 1 else "/out/result.json"), "w"), indent=1)
    print("done")
