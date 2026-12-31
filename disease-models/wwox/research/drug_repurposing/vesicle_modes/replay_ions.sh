#!/usr/bin/env bash
# From the scratch folder, after retrieving vectors and the HCN source workbook.
set -euo pipefail
code=$(cd "$(dirname "$0")" && pwd)
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 TMPDIR="$PWD"
export PYTHONPATH=$code:$code/../vesicle_thiol:$code/../vesicle_reacidification:$code/../vesicle_loading:$code/../../axonal_reserve_20261225
[ "$code" != "$PWD" ] || exit 1
stage() {
 echo "$(date -u +%T) $1"
 python3 -B "$code/$1.py" "${@:2}"
}
stage propagation "$CACHE/hcn.xlsx"
stage ion "$VGT/mosaic" "$PREV/mosaic" "$CACHE/mix" "$PWD"
stage ion_check "$PWD" 50000
stage ion_peers "$PWD"
for t in *.tsv;do cmp "$t" "$code/$t" || echo "Mismatch $t";done
