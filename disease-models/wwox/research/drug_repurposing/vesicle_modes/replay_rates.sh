#!/usr/bin/env bash
# Separate, equal wall-clock challenge plus exact check of the original fixed count run.
set -euo pipefail
code=$(cd "$(dirname "$0")" && pwd)
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 TMPDIR="$PWD"
export PYTHONPATH=$code:$code/../vesicle_thiol:$code/../vesicle_reacidification:$code/../vesicle_loading:$code/../../axonal_reserve_20261225:$CACHE/libs
[ "$code" != "$PWD" ] || exit 1
python3 -B "$code/serial.py" "$PREV/modes.xlsx" "$PWD/rates" 32768 variable
python3 -B "$code/serial.py" "$PREV/modes.xlsx" "$PWD/retest" 32768
for f in retest/*.tsv;do cmp "$f" "serial/${f##*/}";done
python3 -B "$code/rate_match.py" "$PWD/rates"
python3 -B "$code/rate_floor.py" "$PWD/rates"
python3 -B "$code/routing_window.py" "$PWD/rates"
for f in rate_*.tsv preferential.tsv reserve_{cost,size}.tsv;do cmp "$f" "$code/$f";done
