import sys, re, json
sys.path.insert(0, "/home/desktop/.claude/jobs/e79ea6a5/tmp")
import bdgp
D = "/home/desktop/.claude/jobs/e79ea6a5/tmp/"
d = json.load(open(D + "data/vep_all.json"))
ACC_FIRST = {"NM_000495.5:c.2678G>C", "NM_000495.5:c.2918G>A", "NM_000495.5:c.3017G>T", "NM_000495.5:c.3107G>T", "NM_016373.4:c.410G>A"}
INTRON1 = {"NM_016373.4:c.516+1G>A"}   # variant is first intronic base: exon ends one base earlier
SKIP = {"NM_016373.4:c.953C>T"}        # deep exonic, not a boundary base
comp = str.maketrans("ACGT", "TGCA")
rc = lambda s: s.translate(comp)[::-1]
def rows(txt, kind):
    t = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", txt))
    i = t.find("site predictions for")
    t = t[i:]
    # rows: Start End Score ...
    return [(int(a), int(b), float(c)) for a, b, c in re.findall(r"(?<![\d.])(\d{1,3}) (\d{1,3}) (\d\.\d+)", t)]
res = []
for e in d:
    inp = e["input"]
    if inp in SKIP:
        continue
    tc = [t for t in e["transcript_consequences"] if t["transcript_id"].startswith(inp.split(".")[0])][0]
    tstrand = tc["strand"]
    chrom = "chr" + str(e["seq_region_name"]); pos = e["start"]
    ref, alt = e["allele_string"].split("/")
    w = bdgp.seq(chrom, pos - 1 - 40, pos + 40)
    # allele orientation: VEP allele_string for hgvs input is on the forward strand of the genome
    if w[40] != ref:
        ref, alt = ref.translate(comp), alt.translate(comp)
    assert w[40] == ref, (inp, w[40], ref)
    m = w[:40] + alt + w[41:]
    if tstrand == -1:
        w, m = rc(w), rc(m)
    kind = "acceptors" if inp in ACC_FIRST else "donors"
    want = 20 if kind == "acceptors" else (34 if inp in INTRON1 else 35)
    sc = {}
    for name, s in (("wt", w), ("mut", m)):
        out = bdgp.bdgp(">" + name + "\n" + s, kind)
        r = [x for x in rows(out, kind) if x[0] == want]
        sc[name] = r[0][2] if r else 0.0   # no site returned above the 0.01 floor
    res.append({"input": inp, "kind": kind, "strand": tstrand, "wt": sc["wt"], "mut": sc["mut"]})
    print(f"{inp:26} {kind:9} strand={tstrand:2} BDGP wt={sc['wt']:.2f} mut={sc['mut']:.2f}")
json.dump(res, open(D + "data/bdgp_scores.json", "w"), indent=1)
