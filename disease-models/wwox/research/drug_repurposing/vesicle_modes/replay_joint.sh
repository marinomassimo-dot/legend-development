#!/usr/bin/env bash
# Continue after replay_rotation, from the same scratch folder.
set -euo pipefail
code=$(cd "$(dirname "$0")" && pwd)
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 TMPDIR="$PWD"
export PYTHONPATH=$code:$code/../vesicle_thiol:$code/../vesicle_reacidification:$code/../vesicle_loading:$code/../../axonal_reserve_20261225:$CACHE/libs
[ "$code" != "$PWD" ] || exit 1
python3 -B "$code/local_ref.py" "$PWD/humanin" "$PREV" 8192
cmp calibration.tsv "$code/calibration.tsv"
python3 -Bu "$code/joint_time.py" "$PREV/modes.xlsx" "$PWD/coupled" 32768
python3 -B "$code/joint_result.py" "$PWD/coupled" "$PWD/rates"
for f in joint_{totals,benefit,cost,audit}.tsv;do cmp "$code/$f" "$f";done
