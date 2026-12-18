#!/usr/bin/env bash
# Resume each public FASTQ until it is as long as the server says and passes gzip -t.
cd "$(dirname "$0")/sra" || exit 1
get() {
  run="SRR124535$1"
  url="https://ftp.sra.ebi.ac.uk/vol1/fastq/SRR124/0$1/$run/$run.fastq.gz"
  want=""
  for i in $(seq 1 20); do
    want=$(curl -sSI -m 60 "$url" | tr -d '\r' | awk 'tolower($1)=="content-length:"{print $2}')
    [ -n "$want" ] && break
    read -r -t 10 <> <(:) || true
  done
  for i in $(seq 1 200); do
    have=$(stat -c %s "$run.fastq.gz" 2>/dev/null || echo 0)
    [ -n "$want" ] && [ "$have" -ge "$want" ] && break
    curl -sS -C - --speed-limit 20000 --speed-time 60 -o "$run.fastq.gz" "$url" 2>>"$run.curl.log"
  done
  if gzip -t "$run.fastq.gz"; then
    echo "OK $run $(stat -c %s "$run.fastq.gz") of $want"
  else
    echo "FAIL $run $(stat -c %s "$run.fastq.gz") of $want"
  fi
}
for pair in ${PAIRS:-"41 42" "43 44" "45 40"}; do
  for r in $pair; do get "$r" & done
  wait
done
