#!/usr/bin/env bash
# Continue after replay.sh, from the same scratch folder.
set -euo pipefail
code=$(cd "$(dirname "$0")" && pwd)
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 TMPDIR="$PWD"
export PYTHONPATH=$code:$code/../vesicle_thiol:$code/../vesicle_reacidification:$code/../vesicle_loading:$code/../../axonal_reserve_20261225
[ "$code" != "$PWD" ] && [ -f extension_gene.tsv ] || exit 1
stage() {
 echo "$(date -u +%T) $1"
 python3 -B "$code/$1.py" "${@:2}"
}
m=("$VGT/mosaic" "$PREV/mosaic" "$CACHE/mix" "$PWD")
if [[ ${1:-all} =~ ^(all|copies)$ ]];then
 stage common_exon
 stage coverage "$PWD/serial" 32768
 stage copies "$CACHE"
 stage multiclock "$PREV/modes.xlsx" "$PWD/multi" 524288
 stage clock_summary "$PWD/multi" 524288
fi
if [[ ${1:-all} =~ ^(all|challenge)$ ]];then
 stage references "${m[@]}"
 stage recognition "$PWD"
 stage leverage "$PWD"
 stage common_null "$PWD" 50000
 stage holdout "${m[@]}"
 stage holdout_score "$PWD"
fi
if [[ ${1:-all} =~ ^(all|pocket)$ ]];then
 stage sensitivity "$CACHE"
 stage exposure
 stage access "$CACHE/pdb"
 stage surface_test "$CACHE/pdb"
 stage spectrum "$CACHE"
fi
for t in *.tsv;do cmp "$t" "$code/$t" || echo "Mismatch $t";done
