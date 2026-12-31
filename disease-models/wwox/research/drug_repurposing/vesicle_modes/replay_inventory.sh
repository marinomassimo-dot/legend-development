#!/usr/bin/env bash
# Continue after replay_rotation, from the same scratch folder.
set -euo pipefail
code=$(cd "$(dirname "$0")" && pwd)
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 TMPDIR="$PWD"
export PYTHONPATH=$code:$code/../vesicle_thiol:$code/../vesicle_reacidification:$code/../vesicle_loading:$code/../../axonal_reserve_20261225:$CACHE/libs
[ "$code" != "$PWD" ] || exit 1
python3 -Bu "$code/inventory.py" "$PREV/modes.xlsx" "$PWD/inventory" 32768
python3 -B "$code/inventory_result.py" "$PWD/inventory" "$PWD/coupled"
for f in inventory_*.tsv;do cmp "$code/$f" "$f";done
