# ADV-400 own check: COL4A5 control inserts (exon 34 = c.2918-3016, exon 35 = c.3017-3106; GRCh38 chrX, plus strand),
# each exon with 250 nt of flanking intron each side (the exon 8 control layout of section 5), the boundary dinucleotides,
# and the BP-route primers built exactly as insert_primers.py of ADV-376 (4 G + 25-nt attB + 24-nt gene-specific part).
# Read-only public lookup (Ensembl REST), generic client string; stdlib only.
# Run: python3 -I col4a5_inserts.py OUTDIR
import hashlib, math, sys, urllib.request
out = sys.argv[1]
comp = {"A": "T", "T": "A", "G": "C", "C": "G"}
rc = lambda s: "".join(comp[c] for c in reversed(s))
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
ATTB1_F = "ACAAGTTTGTACAAAAAAGCAGGCT"; ATTB2_R = "ACCACTTTGTACAAGAAAGCTGGGT"
def fetch(a, b):
    url = f"https://rest.ensembl.org/sequence/region/human/X:{a}..{b}:1?content-type=text/plain"
    req = urllib.request.Request(url, headers={"User-Agent": "legend-research-client/1.0 (public read-only lookup)"})
    return urllib.request.urlopen(req, timeout=60).read().decode().strip().upper()
EX = {"COL4A5_ex34": (108624236, 108624334, "c.2918-c.3016"), "COL4A5_ex35": (108625705, 108625794, "c.3017-c.3106")}
rows = ["construct\texon_c_span\texon_nt\tinsert_chrX_GRCh38\tinsert_nt\tintron_before_last2\texon_first6\texon_last2\tintron_after_first2\tsha256_insert\tprimer\tgene_specific_part_5to3\tTm_C\tfull_primer_5to3"]
for name, (s, e, cs) in EX.items():
    a, b = s - 250, e + 250
    seq = fetch(a, b)
    assert len(seq) == b - a + 1, (name, len(seq))
    ex = seq[250:250 + (e - s + 1)]
    before, after = seq[248:250], seq[250 + len(ex):250 + len(ex) + 2]
    h = hashlib.sha256(seq.encode()).hexdigest()
    f = seq[:24]; r = rc(seq[-24:])
    assert seq.count(f) == 1 and seq.count(rc(r)) == 1
    base = f"{name}\t{cs}\t{len(ex)}\t{a}-{b}\t{len(seq)}\t{before}\t{ex[:6]}\t{ex[-2:]}\t{after}\t{h}"
    rows.append(f"{base}\tF\t{f}\t{tm(f):.1f}\tGGGG{ATTB1_F}{f}")
    rows.append(f"{base}\tR\t{r}\t{tm(r):.1f}\tGGGG{ATTB2_R}{r}")
open(f"{out}/col4a5_inserts.tsv", "w").write("\n".join(rows) + "\n")
print("\n".join(rows))
