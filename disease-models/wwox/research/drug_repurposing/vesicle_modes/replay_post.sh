#!/usr/bin/env bash
# Can start once replay_human has created the humanin input and aggregate.
set -euo pipefail
code=$(cd "$(dirname "$0")" && pwd)
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 TMPDIR="$PWD"
export PYTHONPATH=$code:$code/../vesicle_thiol:$code/../vesicle_reacidification:$code/../vesicle_loading:$code/../../axonal_reserve_20261225:$CACHE/libs
[ "$code" != "$PWD" ] && [ -f humanin/tian/aggregate.npz ] || exit 1
stage() {
 echo "$(date -u +%T) $1"
 python3 -B "$code/$1.py" "${@:2}"
}
in="$PWD/humanin"
if [[ ${1:-all} =~ ^(split|all)$ ]];then
 stage split_ref "$in"
 stage feature_null "$in" 100000
 stage common_features "$in" 100000
 stage nhe_check "$in" "$ROOT/files"
fi
if [[ ${1:-all} =~ ^(alias|all)$ ]];then
 stage calibrate
 stage aliases "$in"
 stage split_ref "$in" corrected
fi
for t in *.tsv;do cmp "$t" "$code/$t" || echo "Mismatch $t";done
