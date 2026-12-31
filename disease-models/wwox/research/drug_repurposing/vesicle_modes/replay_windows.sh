#!/usr/bin/env bash
# Continue after replay_rotation, from the same scratch folder.
set -euo pipefail
code=$(cd "$(dirname "$0")" && pwd)
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 TMPDIR="$PWD"
export PYTHONPATH=$code:$code/../vesicle_thiol:$code/../vesicle_reacidification:$code/../vesicle_loading:$code/../../axonal_reserve_20261225:$CACHE/libs
[ "$code" != "$PWD" ] || exit 1
python3 -B "$code/contrast_state.py" "$PWD/coupled"
cmp state_grid.tsv "$code/state_grid.tsv"
cmp state_results.tsv "$code/state_results.tsv"
python3 -B "$code/windows.py" "$PREV/modes.xlsx" "$PWD/windows" 32768
python3 -B "$code/window_result.py" "$PWD/windows"
for f in window_*.tsv;do cmp "$code/$f" "$f";done
python3 -B "$code/residual.py" "$PWD/windows"
cmp residual_limits.tsv "$code/residual_limits.tsv"
cmp residual_scale.tsv "$code/residual_scale.tsv"
python3 -B "$code/post_age.py" "$PREV/modes.xlsx"
for f in age_{detail,range,window}.tsv;do cmp "$code/$f" "$f";done
