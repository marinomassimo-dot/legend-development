# ADV-376: vector-anchored primers and every expected RT-PCR product size of the splice-reporter arm, from the held exon table
# and the Ensembl sequences. Stdlib only. Run: python3 -I minigene_sizes.py SEQDIR OUTDIR
# SEQDIR holds: cds.txt, genomic segment files, rat_ins2_cdna.txt, rat_ins2_lookup.json, hs_cdna/*.txt (WWOX and INS transcripts)
import sys, os, json, math, hashlib, glob, itertools
sd, od = sys.argv[1], sys.argv[2]
rd = lambda n: open(os.path.join(sd, n + ".txt")).read().strip()
comp = {"A": "T", "T": "A", "G": "C", "C": "G"}
rc = lambda s: "".join(comp[c] for c in reversed(s))
out = []
w = out.append

# ---------- Tm (same nearest-neighbour model as the ADV-369 receipts) ----------
NN = {"AA":(-7.9,-22.2),"TT":(-7.9,-22.2),"AT":(-7.2,-20.4),"TA":(-7.2,-21.3),"CA":(-8.5,-22.7),"TG":(-8.5,-22.7),"GT":(-8.4,-22.4),"AC":(-8.4,-22.4),
      "CT":(-7.8,-21.0),"AG":(-7.8,-21.0),"GA":(-8.2,-22.2),"TC":(-8.2,-22.2),"CG":(-10.6,-27.2),"GC":(-9.8,-24.4),"GG":(-8.0,-19.9),"CC":(-8.0,-19.9)}
def tm(s, na=0.05, c=250e-9):
    h = s_ = 0.0
    for i in range(len(s) - 1):
        dh, ds = NN[s[i:i+2]]; h += dh; s_ += ds
    for e in (s[0], s[-1]):
        if e in "GC": h += 0.1; s_ += -2.8
        else: h += 2.3; s_ += 4.1
    s_ += 0.368 * (len(s) - 1) * math.log(na)
    return h * 1000.0 / (s_ + 1.987 * math.log(c / 4.0)) - 273.15
gc = lambda s: 100.0 * sum(x in "GC" for x in s) / len(s)

# ---------- 0. segments, and agreement with the ADV-369 receipt hashes ----------
HELD = {"ex4": "2748520beec805217c2b4a0eb142d042f3ae9955b2ae1c93638a67f6c02df025",
        "in4_5p150": "33d44fcec7e0b4b8c8bf86272fbffe03a5d502f40313e4148ffa05e2ece55daa",
        "in4_3p250": "5784a20106fd9209947839ba83fcf7c4576b9d5d7ff179c718569d87a20f6990",
        "ex5": "fcb6c4d6ec2bb51aec46bc2f97924b0f3b4a4798482f8460ed664a7f7134e9a7",
        "in5_5p250": "abbc3fbf6299cdf7e2d2ab47b5de8d3d411e642eaed957e77f19c3c3a8a033ce",
        "in5_3p150": "26358060e7e024924132d249e0fd02e78f9faff001e478296a4d7b714d0e4da3",
        "ex6": "d1641485d049d1545cb80f552a5468e8e00ac95fa03d5b685376025914f81539",
        "in6_5p150": "e26f07828a4fb06da64b6e9ab7b96900000766fb9f2e8af9882ff44139424652"}
COORD = {"in3_3p250": (78114726, 78114975), "ex4": (78114976, 78115154), "in4_5p150": (78115155, 78115304), "in4_3p250": (78163933, 78164182),
         "ex5": (78164183, 78164289), "in5_5p250": (78164290, 78164539), "in5_3p150": (78386710, 78386859), "ex6": (78386860, 78386948),
         "in6_5p150": (78386949, 78387098), "in7_3p250": (78432238, 78432487), "ex8": (78432488, 78432752), "in8_5p250": (78432753, 78433002)}
seg = {}
w("# 1. segments (GRCh38 plus strand, Ensembl REST, fetched 2026-12-03): length, sha256, and agreement with the ADV-369 receipt where one exists")
w("segment\tchr16_start\tchr16_end\tlength\tsha256\tmatches_ADV369_receipt")
for k, (a, b) in COORD.items():
    s = rd(k); assert len(s) == b - a + 1, k; seg[k] = s
    h = hashlib.sha256(s.encode()).hexdigest()
    w(f"{k}\t{a}\t{b}\t{len(s)}\t{h}\t{('YES' if h == HELD[k] else 'NO') if k in HELD else 'new segment'}")
    if k in HELD: assert h == HELD[k], "segment differs from ADV-369 receipt: " + k
cds = rd("cds")
EXONLEN = {4: 179, 5: 107, 6: 89, 8: 265}
assert (len(seg["ex4"]), len(seg["ex5"]), len(seg["ex6"]), len(seg["ex8"])) == (179, 107, 89, 265)
# held exon boundaries inside the CDS (c. numbering)
assert cds[230:409] == seg["ex4"] and cds[409:516] == seg["ex5"] and cds[516:605] == seg["ex6"] and cds[791:1056] == seg["ex8"]
w("# exon sequences of the genomic segments equal c.231-409, c.410-516, c.517-605 and c.792-1056 of the CDS: YES")
w("")

# ---------- 2. the vector exons: rat Ins2 exons 2 and 3 (read from the Ensembl rat transcript), published primers ----------
lk = json.load(open(os.path.join(sd, "rat_ins2_lookup.json")))
t = [x for x in lk["Transcript"] if x["id"] == "ENSRNOT00000027656"][0]
ex_len = [e["end"] - e["start"] + 1 for e in sorted(t["Exon"], key=lambda e: -e["start"])]   # minus strand: transcript order = descending start
ins = rd("rat_ins2_cdna")
assert len(ins) == sum(ex_len), (len(ins), ex_len)
j23 = ex_len[0] + ex_len[1]                      # 0-based index of the first exon-3 base in the cDNA
w("# 2. vector exons (rat Ins2, Ensembl ENSRNOT00000027656, GRCr8; the public vector map does not annotate them; the vector sequence file needs a login and was not read)")
w(f"rat Ins2 exon lengths in transcript order = {ex_len}; exon2|exon3 junction between cDNA nt {j23} and {j23+1} (1-based)")
PUB_F, PUB_R = "CAGCACCTTTGTGGTTCTCA", "AGAGCAGATGCTGGTGCAG"
w("published pair (Payer et al., NAR 2019, PMID 30418605, methods, 'primers binding within the rat insulin exons'; used in 293T cells)")
def place(name, F, R):
    f = ins.find(F); r = ins.find(rc(R))
    assert f >= 0 and r >= 0 and ins.count(F) == 1 and ins.count(rc(R)) == 1
    fe, rs, re_ = f + len(F), r + 1, r + len(R)
    exF = 2 if f + len(F) <= ex_len[0] + ex_len[1] and f >= ex_len[0] else None
    exR = 3 if r >= j23 else None
    assert exF == 2 and exR == 3, (name, f, r)
    V = re_ - f                                   # product on the spliced rat cDNA (exons 2 and 3 joined)
    w(f"{name}\tF {F} cDNA {f+1}-{f+len(F)} exon 2 (3' end {j23-(f+len(F))} nt before the junction)\tR {R} (reverse strand) cDNA {r+1}-{r+len(R)} exon 3 ({r-j23} nt after the junction)\tTm F {tm(F):.1f} C, R {tm(R):.1f} C\tGC F {gc(F):.0f}% R {gc(R):.0f}%\tinsulin-only product V = {V} nt")
    return V
V1 = place("V1", PUB_F, PUB_R)
w("")

# ---------- 3. specificity: ungapped best placement of every primer on all human WWOX and INS transcript cDNAs, both strands ----------
tx = {}
for f in sorted(glob.glob(os.path.join(sd, "hs_cdna", "*.txt"))):
    tx[os.path.basename(f)[:-4]] = open(f).read().strip()
wid = set(open(os.path.join(sd, "wwox_ids.txt")).read().split()); iid = set(open(os.path.join(sd, "ins_ids.txt")).read().split())
assert len(wid) == 30 and len(iid) == 6 and set(tx) == wid | iid
def scan(p):
    best = {"WWOX": (99, ""), "INS": (99, "")}; run3 = {"WWOX": 0, "INS": 0}
    for strand_seq in (p, rc(p)):
        pass
    for g, ids in (("WWOX", sorted(wid)), ("INS", sorted(iid))):
        for i in ids:
            s = tx[i]
            for q, orient in ((p, "+"), (rc(p), "-")):
                for k in range(len(s) - len(q) + 1):
                    sub = s[k:k+len(q)]
                    mm = sum(a != b for a, b in zip(sub, q))
                    if mm < best[g][0]: best[g] = (mm, i)
                    # 3' end of the primer: for orient '+' the primer 3' end is the right end of sub, for '-' the left end
                    n = 0
                    seq1, seq2 = (sub[::-1], q[::-1]) if orient == "+" else (sub, q)
                    for a, b in zip(seq1, seq2):
                        if a == b: n += 1
                        else: break
                    run3[g] = max(run3[g], n)
    return best, run3

# ---------- 2b. a shorter vector-anchored pair near the exon2|exon3 junction (designed here, not published, not tested) ----------
def okp(s):
    if not 40 <= gc(s) <= 60: return False
    if any(r * 4 in s for r in "ACGT"): return False
    if sum(x in "GC" for x in s[-5:]) > 3: return False
    return True
candF, candR = [], []
for L in range(19, 25):
    for e in range(j23 - 45, j23 - 19):          # forward primer 3' end 20..45 nt before the junction, wholly in exon 2
        s = ins[e - L:e]
        if e - L >= ex_len[0] and okp(s): candF.append((abs(tm(s) - 60.0) + 0.05 * (j23 - e), s, e - L + 1, e))
    for st in range(j23 + 20, j23 + 46):         # reverse primer 5' end 20..45 nt after the junction, wholly in exon 3
        s = ins[st:st + L]
        if st + L <= len(ins) and okp(rc(s)): candR.append((abs(tm(rc(s)) - 60.0) + 0.05 * (st - j23), rc(s), st + 1, st + L))
candF.sort(); candR.sort()
def safe(p):   # at least 5 mismatches over the full primer on every WWOX transcript cDNA and at least 4 on every INS transcript cDNA, both strands
    b, _ = scan(p); return b["WWOX"][0] >= 5 and b["INS"][0] >= 4
F2 = next(c[1] for c in candF if safe(c[1])); R2 = next(c[1] for c in candR if safe(c[1]))
V2 = place("V2", F2, R2)
w("")

w("# 3. host specificity (ungapped; minimum mismatches of the full primer over every placement, and the longest exact match at the 3' end, over 30 WWOX and 6 INS Ensembl transcript cDNAs, both strands; scan of 2026-12-03)")
w("primer\tbest_placement_gene\tmin_mismatches_full_primer\tlongest_exact_3prime_match_nt_at_any_placement")
SPEC = {}
for nm, p in (("V1_F", PUB_F), ("V1_R", PUB_R), ("V2_F", F2), ("V2_R", R2)):
    b, r3 = scan(p); SPEC[nm] = (b, r3)
    for g in ("WWOX", "INS"): w(f"{nm}\t{g} ({b[g][1]})\t{b[g][0]}\t{r3[g]}")
w("note: ungapped transcript-level scan only; no genome-wide or transcriptome-wide specificity search was run; the laboratory runs its own check")
w("")

# ---------- 4. spliced products of the reporter arm ----------
# Construct definitions (insert order, genomic orientation plus strand). Outcomes are built from the sequences; the product
# is V + (nt of the insert exons that end up between the two insulin exons).
mut = {}
def mutate(name, seqname, pos0, ref, alt):
    s = seg[seqname]; assert s[pos0] == ref, name; return s[:pos0] + alt + s[pos0+1:]
ex5_mut = mutate("c.410G>A", "ex5", 0, "G", "A")
ex5_len = len(seg["ex5"])
# cryptic acceptors inside exon 5 (AGs at c.410-411 (variant-made), c.425-426, c.466-467), and upstream intron-4 AGs
w("# 4a. cryptic acceptor catalogue recomputed from the sequence (mutant background c.410G>A)")
ag_exon = [i for i in range(0, ex5_len - 2) if ex5_mut[i:i+2] == "AG"]
in4 = seg["in4_3p250"]
ag_in4 = [i for i in range(0, len(in4) - 1) if in4[i:i+2] == "AG"]
w("AG dinucleotides inside exon 5 (mutant), 0-based offset in exon 5 -> exon 5 would start at the base after the AG: " + ", ".join(f"c.{410+i}-{411+i} (loses {i+2} nt)" for i in ag_exon))
extra_in4 = [len(in4) - (i + 2) for i in ag_in4]
w(f"AG dinucleotides in the last 250 nt of intron 4: {len(ag_in4)} including the canonical acceptor AG at the intron's last two bases (extra 0 = the normal product); the {len(ag_in4)-1} upstream ones add these nt to exon 5: {[x for x in extra_in4 if x > 0]}")
assert extra_in4[-1] == 0 and len([x for x in extra_in4 if x > 0]) == 8
# ADV-369 listed eight, the largest 227; the list is the AGs whose downstream intron bases ALL lie in the insert, i.e. all of them here
CR = [("normal", 0), ("exon 5 skipped (all 107 nt)", -107)]
for i in ag_exon:   # every AG inside the mutant exon 5; the exon would start at the base after the AG
    CR.append((f"cryptic acceptor c.{412+i} (AG at c.{410+i}-{411+i}, {i+2} nt lost)" + (" [variant-made AG]" if i == 0 else ""), -(i + 2)))
for e in sorted(x for x in extra_in4 if x > 0): CR.append((f"intron-4 acceptor, +{e} nt", +e))
# check the three exonic cryptic AGs really are AGs at the stated places in the mutant exon 5 (base after the AG becomes the first exon base)
assert ex5_mut[0:2] == "AG" and ex5_mut[15:17] == "AG" and ex5_mut[56:58] == "AG", (ex5_mut[0:2], ex5_mut[15:17], ex5_mut[56:58])
w("exonic AGs verified in the mutant exon 5: offsets 0-1 (c.410-411), 15-16 (c.425-426; exon would start at c.427), 56-57 (c.466-467; start at c.468): YES")
w("")

def sizes(V, base_ex, name, constructs_rows):
    pass

def table(title, V, inserts):
    # inserts: dict construct -> list of (outcome label, spliced insert-exon nt)
    for cname, rows in inserts.items():
        w(f"## {title} | {cname} | V = {V}")
        w("outcome\tinsert_exon_nt\tproduct_nt")
        prod = []
        for lab, n in rows:
            w(f"{lab}\t{n}\t{V + n}"); prod.append((V + n, lab))
        prod.sort()
        gaps = [(prod[i+1][0] - prod[i][0], prod[i][1], prod[i+1][1]) for i in range(len(prod) - 1)]
        mn = min(g for g in gaps)
        dup = [g for g in gaps if g[0] == 0]
        w(f"smallest difference between two distinct outcomes in this construct: {mn[0]} nt ({mn[1]} vs {mn[2]}); outcomes with identical size: {len(dup)}" + ("" if not dup else " -> " + "; ".join(f"{a} = {b}" for _, a, b in dup)))
        w("")

L4, L5, L6 = EXONLEN[4], EXONLEN[5], EXONLEN[6]
# M1' = exon 5 alone: in4 3' 250 + exon 5 + in5 5' 250 (607 nt, unchanged from the brief)
m1_rows = [(lab, L5 + d) for lab, d in CR]
# M2' = in3 3' 250 + exon 4 + in4 5' 150 + in4 3' 250 + exon 5 + in5 5' 250 + in5 3' 150 + exon 6 + in6 5' 150
m2_rows = []
for lab, d in CR:
    m2_rows.append((lab if lab != "normal" else "normal (exons 4+5+6)", L4 + L5 + L6 + d))
m2_rows[1:2] = [("exon 5 skipped (all 107 nt)", L4 + L6)]
m2_rows += [("exon 4 skipped", L5 + L6), ("exon 6 skipped", L4 + L5), ("exons 4+5 skipped", L6), ("exons 5+6 skipped", L4),
            ("exons 4+6 skipped (exon 5 only)", L5), ("exons 4+5+6 skipped (insulin exons only)", 0)]
ex8_rows = [("normal (exon 8)", EXONLEN[8]), ("exon 8 skipped (insulin exons only)", 0)]
for nm, V in (("pair V1 (published)", V1), ("pair V2 (short, designed here)", V2)):
    table(nm, V, {"M1 (exon 5 alone; 607-nt insert)": m1_rows, "M2' (M2 plus intron 3 and intron 6 flanks; 1,575-nt insert)": m2_rows, "exon 8 backbone control (765-nt insert)": ex8_rows})

w("# 4b. insert sizes")
M1 = 250 + L5 + 250
M2o = L4 + 150 + 250 + L5 + 250 + 150 + L6                    # M2 as written in the brief
M2p = 250 + M2o + 150                                          # with intron 3 3' 250 before exon 4 and intron 6 5' 150 after exon 6
w(f"M1 = {M1}; M2 as in the brief = {M2o} (starts at the first base of exon 4, ends at the last base of exon 6: no acceptor for exon 4 and no donor for exon 6 inside the insert); M2' = in3 3' 250 + M2 + in6 5' 150 = {M2p}; exon 8 control = {250+EXONLEN[8]+250}")
w("")
# ---------- 5. is the M2-as-written defect real? first and last bases of the insert, and the splice signals they lack ----------
w("# 5. M2 as written: what lies at each end of the insert")
w(f"first 20 nt of M2 (exon 4 start): {seg['ex4'][:20]}  (no intron 3 acceptor AG precedes it inside the insert)")
w(f"last 20 nt of M2 (exon 6 end): {seg['ex6'][-20:]}  (no intron 6 donor GT follows it inside the insert)")
w(f"first 12 nt of intron 6 (added in M2', the donor side of exon 6): {seg['in6_5p150'][:12]}")
w(f"last 12 nt of intron 3 (added in M2', the acceptor side of exon 4): {seg['in3_3p250'][-12:]}")
open(os.path.join(od, "minigene_sizes.txt"), "w").write("\n".join(out) + "\n")
print("\n".join(out))
