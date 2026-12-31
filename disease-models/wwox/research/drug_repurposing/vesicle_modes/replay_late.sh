#!/usr/bin/env bash
# Continue after replay_rotation, from the same scratch folder.
set -euo pipefail
code=$(cd "$(dirname "$0")" && pwd)
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 TMPDIR="$PWD"
export PYTHONPATH=$code:$code/../vesicle_thiol:$code/../vesicle_reacidification:$code/../vesicle_loading:$code/../../axonal_reserve_20261225:$CACHE/libs
[ "$code" != "$PWD" ] || exit 1
python3 -B "$code/v1a_access.py" "$CACHE/pdb"
for f in site_a_*.tsv;do cmp "$code/$f" "$f";done
python3 -Bu "$code/late.py" "$PREV/modes.xlsx" "$PWD/late" 32768
python3 -B "$code/late_result.py" "$PWD/late" "$PWD/rates"
for f in late_*.tsv;do cmp "$code/$f" "$f";done
