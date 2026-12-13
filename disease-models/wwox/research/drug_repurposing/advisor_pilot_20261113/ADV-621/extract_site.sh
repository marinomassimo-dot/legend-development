#!/usr/bin/env bash
# usage: extract_site.sh <job_dir>   (needs ref/targets.json and sra/*.fastq.gz)
cd "$1" || exit 1
python3 -I -c '
import json
W=json.load(open("ref/targets.json"))["genes"]["WWOX"]; c=W.find("CATGGCAGCGCTGCGCTACG")+17
rc=lambda s:s.translate(str.maketrans("ACGT","TGCA"))[::-1]
open("ref/site_pat.txt","w").write("".join(s+"\n"+rc(s)+"\n" for s in (W[c-16:c],W[c:c+16])))'
for n in 40 41 42 43 44 45; do (zcat sra/SRR124535$n.fastq.gz | LC_ALL=C grep -F -f ref/site_pat.txt > out/site_$n.txt) & done; wait
