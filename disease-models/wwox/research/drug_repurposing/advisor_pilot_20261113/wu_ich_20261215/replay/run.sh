#!/usr/bin/env bash
# Run in a new scratch directory with the scripts and requirements installed.
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=2
for a in 266873 279874 296792; do
  u="https://ftp.ncbi.nlm.nih.gov/geo/series/GSE${a:0:3}nnn/GSE$a"
  curl -fsSL --retry 3 "$u/soft/GSE${a}_family.soft.gz" -o "$a.soft.gz"
done
curl -fsSL --retry 3 "$u/suppl/GSE296792_Normalized_mRNA_counts_v1.csv.gz" -o GSE296792_Normalized_mRNA_counts_v1.csv.gz
for db in hg38 mm10; do curl -fsSL --retry 3 "https://hgdownload.soe.ucsc.edu/goldenPath/$db/database/ncbiRefSeqCurated.txt.gz" -o "$db.gz"; done
python gsm.py
grep -v '  supp' inputs.sha256 | sha256sum -c -
python prepare.py
python exact.py
for k in A H M; do python analysis.py "$k"; done
python contrast.py A H M
python sensitivity.py A M
python matched.py
python blood.py
