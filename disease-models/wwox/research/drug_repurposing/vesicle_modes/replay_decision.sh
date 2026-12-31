#!/usr/bin/env bash
# Continue after replay_rotation, from the same scratch folder.
set -euo pipefail
code=$(cd "$(dirname "$0")" && pwd)
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 TMPDIR="$PWD"
export PYTHONPATH=$code:$code/../vesicle_thiol:$code/../vesicle_reacidification:$code/../vesicle_loading:$code/../../axonal_reserve_20261225:$CACHE/libs
[ "$code" != "$PWD" ] || exit 1
python3 -B "$code/reserve_leak.py" "$PWD"
python3 -B "$code/intact.py"
python3 -B "$code/headroom.py"
python3 -B "$code/isolated.py" "$CACHE"
python3 -B "$code/isolated_check.py" "$CACHE"
for f in isolated_*.tsv reserve_{leak,headroom}.tsv intact_rank.tsv;do cmp "$f" "$code/$f";done
python3 -B "$code/cck_output.py" "$CACHE"
python3 -B "$code/cck_bounds.py" "$CACHE"
python3 -B "$code/cck_wwox.py" "$VGT/mosaic" "$PREV/mosaic" "$CACHE/mix" "$PWD"
python3 -B "$code/thinning.py" "$PWD/humanin" 32768
for f in cck*.tsv thinning*.tsv;do cmp "$f" "$code/$f";done
python3 -B "$code/empirical_trace.py" "$PWD/humanin" "$PREV" 8192
for f in switch_*.tsv;do cmp "$f" "$code/$f";done
