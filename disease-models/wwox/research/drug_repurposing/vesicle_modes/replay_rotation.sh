#!/usr/bin/env bash
set -euo pipefail
code=$(cd "$(dirname "$0")" && pwd)
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 TMPDIR="$PWD"
export PYTHONPATH=$code:$code/../vesicle_thiol:$code/../vesicle_reacidification:$code/../vesicle_loading:$code/../../axonal_reserve_20261225:$CACHE/libs
[ "$code" != "$PWD" ] || exit 1
python3 -B "$code/reserve_test.py" "$PREV/modes.xlsx" "$PWD/rotate" 8192
python3 -B "$code/reserve_analyse.py" "$PWD"
for f in reserve_{rotation,escape}.tsv;do cmp "$f" "$code/$f";done
