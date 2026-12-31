#!/usr/bin/env bash
# After replay_joint from the same scratch folder.
set -euo pipefail
code=$(cd "$(dirname "$0")" && pwd)
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 TMPDIR="$PWD"
export PYTHONPATH=$code:$code/../vesicle_thiol:$code/../vesicle_reacidification:$code/../vesicle_loading:$code/../../axonal_reserve_20261225:$CACHE/libs
[ "$code" != "$PWD" ] || exit 1
python3 -B "$code/receiver.py" "$PREV/modes.xlsx" "$PWD/receiver" 16384
python3 -B "$code/receiver_result.py" "$PWD/receiver"
for f in receiver_*.tsv;do cmp "$code/$f" "$f";done
