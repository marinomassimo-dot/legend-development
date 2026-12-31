#!/bin/bash
# Local, offline. Arguments are a populated scratch root, public supplement root and new output.
set -euo pipefail
F=$(cd "$(dirname "$0")" && pwd)
B=$(realpath "$1")
PUBSUP=$(realpath "$2")
o=$(realpath -m "$3")
mkdir -p "$o"
A=$B/syn
export OPENBLAS_NUM_THREADS=1
export PYTHONPATH="${PYTHONPATH:-}:$F/../protection_activation_recovery:$F"
run() { local script=$1;shift; echo "$script";python3 -B "$F/$script.py" "$@"; }
for script in inputs omit exc;do run "$script" "$B/nuc" "$o" "$B/nuc/matrix-cache.npz";done
run bulk "$B/bulk" "$o"
run doc "$B/bulk" "$o"
run normalized "$PUBSUP" "$o"
run normalized "$PUBSUP" "$o" doc_norm.tsv
run iso "$B/bulk" "$o"
run longread "$B/bed" "$o"
run termination "$B" "$o"
run cleave "$B" "$o"
for row in '1 32 first' '33 64 second' '65 100 third';do
 read -r lo hi label <<<"$row"
 for script in contrast decay blank;do
   if [[ $script == blank && $lo == 1 ]];then continue;fi
   run "$script" "$A" "$o" "$lo" "$hi" "$label"
 done
done
run holding "$A" "$o" 1 32 first
run holding "$A" "$o" 33 100 second
for script in injection area paired branch_decay relay_test;do run "$script" "$A" "$o";done
run figures "$B" "$o"
run mates "$B/mates" "$o" r2
run mates "$B/cortex" "$o" ctx
run markers "$o" r1 r2 ctx
if [[ -f $F/ctxr2qc.tsv ]];then
 run mates "$B/cortex" "$o" ctxr2
 run markers "$o" ctxr2
fi
run allstarts "$B/mates" "$o"
run sham_test "$A" "$o"
run onset "$A" "$o"
run within "$A" "$o"
run quiet "$A" "$o"
run triple "$A" "$o"
run cutoff "$A" "$o"
run pathways "$A" "$o"
run reciprocal "$A" "$o"
run common "$A" "$o"
run doc_models "$B/bulk" "$o"
run doc_end "$B/bulk" "$o"
