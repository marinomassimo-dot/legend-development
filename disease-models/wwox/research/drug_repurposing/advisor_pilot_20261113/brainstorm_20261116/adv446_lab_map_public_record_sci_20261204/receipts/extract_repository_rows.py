#!/usr/bin/env python3
"""ADV-446: extract Wwox rows from the IMSR gene-level report and the MGI phenotypic allele report (saved 2026-12-04).

Usage: python3 -I extract_repository_rows.py RAW_DIR OUT_DIR
Writes imsr_gene_level_wwox_20261204.tsv, mgi_wwox_alleles_20261204.tsv, raw_page_sha256_20261204.tsv.
Raw pages are not copied into the repository (ADV-393 convention); their SHA-256 prefixes are.
"""
import collections
import hashlib
import sys

R, D = sys.argv[1], sys.argv[2]
rows = [l.rstrip("\n").split("\t") for l in open(R + "/imsr_wwox.txt")]
seen, out = set(), []
for r in rows[1:]:
    key = (r[1], r[3], r[4])
    if key in seen:
        continue
    seen.add(key)
    out.append([r[1], r[2], r[3], r[4], r[6]])
cnt = collections.Counter((o[2], o[3]) for o in out)
with open(D + "/imsr_gene_level_wwox_20261204.tsv", "w") as f:
    f.write("# IMSR gene-level report query=Wwox, fetched 2026-12-04; distinct strain/stock rows. The gene-level report omits allele-linked JAX stocks (ADV-393 section 7).\n")
    f.write("strain_id\tname\trepository\tstate\ttype\n")
    for o in out:
        f.write("\t".join(o) + "\n")
print(len(out), "distinct IMSR rows", dict(cnt))
mg = [l.rstrip("\n").split("\t") for l in open(R + "/mgi_pheno_allele.rpt") if len(l.split("\t")) > 4 and l.split("\t")[1].startswith("Wwox<")]
with open(D + "/mgi_wwox_alleles_20261204.tsv", "w") as f:
    f.write("# MGI_PhenotypicAllele.rpt rows whose allele symbol starts Wwox<, fetched 2026-12-04\nsymbol\tmgi_id\ttype\tattributes\n")
    for r in mg:
        f.write("\t".join([r[1], r[0], r[3], r[4]]) + "\n")
print(len(mg), "MGI Wwox allele rows")
names = ["imsr_wwox.txt", "mgi_pheno_allele.rpt", "allele_7541100.html", "allele_5819376.html", "allele_5819378.html",
         "r_6593149f.html", "ag2.html", "ag3.html", "emma.html", "r_70f84dc0.html"]
with open(D + "/raw_page_sha256_20261204.tsv", "w") as f:
    f.write("raw_file\tsha256_prefix16\n")
    for n in names:
        f.write(n + "\t" + hashlib.sha256(open(R + "/" + n, "rb").read()).hexdigest()[:16] + "\n")
