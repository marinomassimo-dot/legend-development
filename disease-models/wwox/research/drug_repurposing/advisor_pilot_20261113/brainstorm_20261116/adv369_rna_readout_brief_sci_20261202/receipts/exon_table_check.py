# ADV-369: rebuild the exon table of ENST00000566780 from the Ensembl lookup (exons, genomic) and the cDNA,
# compare with the held table (splice_allele_rna_evidence_20260922.md 2.2). Stdlib only. Run: python3 -I exon_table_check.py LOOKUP.json CDNA.json OUTDIR
import json, sys, os
lk = json.load(open(sys.argv[1])); cd = json.load(open(sys.argv[2]))["seq"]
tr = lk
ex = sorted(tr["Exon"], key=lambda e: e["start"])
strand = tr["strand"]
tl_start, tl_end = tr["Translation"]["start"], tr["Translation"]["end"]
print("strand", strand, "transcript", tr["id"], "cDNA length", len(cd))
rows = []; pos = 0
for i, e in enumerate(ex, 1):
    L = e["end"] - e["start"] + 1
    rows.append((i, e["start"], e["end"], L, pos + 1, pos + L)); pos += L
# CDS start in transcript coordinates: sum of exon bases before translation start
cds0 = None; acc = 0
for (i, s, en, L, a, b) in rows:
    if s <= tl_start <= en: cds0 = acc + (tl_start - s) + 1
    acc += L
print("CDS starts at transcript position", cds0)
held = {1:(1,107,107),2:(108,172,65),3:(173,230,58),4:(231,409,179),5:(410,516,107),6:(517,605,89),7:(606,791,186),8:(792,1056,265),9:(1057,1245,189)}
out = ["exon\tgenomic_start\tgenomic_end\texon_nt\ttx_start\ttx_end\tcDNA_c_start\tcDNA_c_end\tcoding_nt\theld_c_span\theld_coding_nt\tmatch"]
for (i, s, en, L, a, b) in rows:
    cs = a - cds0 + 1; ce = b - cds0 + 1
    cs_c = max(cs, 1); ce_c = min(ce, 1245)
    cod = max(0, ce_c - cs_c + 1)
    h = held[i]
    match = (cs_c == h[0] and ce_c == h[1] and cod == h[2])
    out.append(f"{i}\t{s}\t{en}\t{L}\t{a}\t{b}\t{cs}\t{ce}\t{cod}\t{h[0]}-{h[1]}\t{h[2]}\t{match}")
print("\n".join(out))
open(os.path.join(sys.argv[3], "exon_table_check.tsv"), "w").write("\n".join(out) + "\n")
# held genomic 1-based starts for exon 5
print("held exon 5 genomic 78,164,183-78,164,289")
# CDS and protein check
cds = cd[cds0 - 1: cds0 - 1 + 1245]
print("CDS head", cds[:12], "tail", cds[-6:], "length", len(cds))
codon = {}
import itertools
b = "TCAG"; aa = "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG"
for n, (x, y, z) in enumerate(itertools.product(b, b, b)): codon[x + y + z] = aa[n]
prot = "".join(codon[cds[i:i+3]] for i in range(0, 1245, 3))
print("protein length", len(prot) - 1, "starts", prot[:20], "G137", prot[136], "Q230", prot[229], "S318", prot[317])
open(os.path.join(sys.argv[3], "cds.txt"), "w").write(cds + "\n")
