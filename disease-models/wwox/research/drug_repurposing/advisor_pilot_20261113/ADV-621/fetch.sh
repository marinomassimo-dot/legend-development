#!/usr/bin/env bash
# usage: fetch.sh <out_dir> <run suffix 40..45>...
out=$1; shift
for n in "$@"; do
  r=SRR124535$n
  url=https://ftp.sra.ebi.ac.uk/vol1/fastq/SRR124/0$n/$r/$r.fastq.gz
  curl -sS -f -C - --retry 30 --retry-delay 10 --retry-all-errors --speed-limit 20000 --speed-time 120 -o "$out/$r.fastq.gz" "$url"
  echo "$r exit=$? bytes=$(stat -c %s "$out/$r.fastq.gz")"
done
