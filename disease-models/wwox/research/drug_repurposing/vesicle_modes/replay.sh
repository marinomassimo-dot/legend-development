#!/usr/bin/env bash
# Run in a new scratch directory. See README for the public inputs and environment variables.
set -euo pipefail
code=$(cd "$(dirname "$0")" && pwd)
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 TMPDIR="$PWD"
export PYTHONPATH=$code:$code/../vesicle_thiol:$code/../vesicle_reacidification:$code/../vesicle_loading:$code/../../axonal_reserve_20261225
[ "$code" != "$PWD" ] && [ -f "$CACHE/panel/SRR12453545.ok" ] || exit 1
stage() {
 echo "$(date -u +%T) $1"
 python3 -B "$code/$1.py" "${@:2}"
}
m=("$VGT/mosaic" "$PREV/mosaic" "$CACHE/mix" "$PWD")
if [[ ${1:-all} =~ ^(all|kinetics)$ ]]; then
 stage lifetimes "$CACHE"
 stage observed "$PREV/modes.xlsx"
 stage finite "$PREV/modes.xlsx" 73 500
 stage ac_check
 stage renewal "$PREV/modes.xlsx"
 stage dependence
 stage amplitude
 stage opportunity "$PREV/modes.xlsx" 512 4096 "$PWD/opportunity"
 stage opp_result "$PWD/opportunity"
 stage across "$PWD/opportunity"
 stage depression
 stage serial "$PREV/modes.xlsx" "$PWD/serial" 32768
 stage reuse_result "$PWD/serial" 32768
fi
if [[ ${1:-all} =~ ^(all|rna)$ ]]; then
 stage routing "$ROOT/files" "$PREV"
 stage youth "$VGT/nuclear.npz"
 stage gate_check "$VGT/nuclear.npz" "$ROOT/files"
 stage endosome "$FLY"
 stage older "$ROOT/files"
 stage late_check "$ROOT/files"
 stage cassette "$CACHE/panel" "$ROOT/files"
 stage netrin "$ROOT/files" "$CACHE"
 stage annotation_sensitivity "$CACHE/panel"
 stage recheck "$VGT/nuclear.npz" "$ROOT/files"
 stage domains "$ROOT/files" "$CACHE"
 stage human_check "$CACHE"
 stage drug "$CACHE"
 stage transfer "$ROOT/files" "$CACHE"
 stage burden "$ROOT/files" "$CACHE"
fi
if [[ ${1:-all} =~ ^(all|perturb)$ ]]; then
 stage prepare "${m[@]}"
 stage paired "$PWD"
 stage specificity "$PWD" PV I nonPV SST
 stage random_check "$PWD" 50000
 stage confirm "${m[@]}"
 stage tldc_null "${m[@]}" null
 stage tldc_null "${m[@]}" other
 stage traffic "${m[@]}" check
 stage traffic_check "${m[@]}"
fi
for t in *.tsv;do cmp "$t" "$code/$t" || echo "Mismatch $t";done
