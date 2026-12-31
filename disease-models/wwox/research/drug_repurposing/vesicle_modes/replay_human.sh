#!/usr/bin/env bash
# Continue after replay_ions.sh from scratch. No raw inputs in version control.
set -euo pipefail
code=$(cd "$(dirname "$0")" && pwd)
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 TMPDIR="$PWD"
export PYTHONPATH=$code:$code/../vesicle_thiol:$code/../vesicle_reacidification:$code/../vesicle_loading:$code/../../axonal_reserve_20261225:$CACHE/libs
[ "$code" != "$PWD" ] && [ -f extension_gene.tsv ] || exit 1
stage() {
 echo "$(date -u +%T) $1"
 python3 -B "$code/$1.py" "${@:2}"
}
in="$PWD/humanin"
mkdir -p "$in/tian"
for f in "$CACHE"/{number,neural,crop}.xlsx "$CACHE/kinetics.tif";do
  if ! test -L "$in/${f##*/}";then ln -s "$f" "$in/";fi
done
for f in "$CACHE"/tian/*.{h5,h5ad};do
  if ! test -L "$in/tian/${f##*/}";then ln -s "$f" "$in/tian/";fi
done
if [[ ${1:-all} =~ ^(mouse|all)$ ]];then
 stage external "$VGT/mosaic" "$PREV/mosaic" "$CACHE/mix" "$PWD"
 stage contrast "$PWD"
fi
if [[ ${1:-all} =~ ^(profiles|all)$ ]];then
 stage tian "$in"
 stage tian_link "$in"
 stage tian_subset "$in"
 stage tian_null "$in" 100000
 stage tian_selection "$in"
 stage tian_all "$in" lane 262144
 stage tian_all "$in" state 262144
 stage tian_benchmark "$in" 32768
fi
if [[ ${1:-all} =~ ^(field|all)$ ]];then
 stage movie "$in"
 stage recross "$in"
 stage leak "$PREV"
 stage known "$in" "$PREV" 32768
 stage challenge "$in" "$PREV" 8192
fi
for t in *.tsv;do cmp "$t" "$code/$t" || echo "Mismatch $t";done
