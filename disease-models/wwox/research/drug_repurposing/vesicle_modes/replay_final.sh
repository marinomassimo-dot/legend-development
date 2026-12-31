#!/usr/bin/env bash
# Can start once replay_human has created the humanin input and aggregate.
set -euo pipefail
code=$(cd "$(dirname "$0")" && pwd)
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 TMPDIR="$PWD"
export PYTHONPATH=$code:$code/../vesicle_thiol:$code/../vesicle_reacidification:$code/../vesicle_loading:$code/../../axonal_reserve_20261225:$CACHE/libs
[ "$code" != "$PWD" ] && [ -f humanin/tian/aggregate.npz ] || exit 1
stage() {
 echo "$(date -u +%T) $1"
 python3 -B "$code/$1.py" "${@:2}"
}
in="$PWD/humanin"
stage bypass "$VGT/nuclear.npz" "$ROOT/files"
stage pde "$VGT/mosaic" "$PREV/mosaic" "$CACHE/mix" "$PWD"
stage pde_weights
stage subunit compute "$VGT/mosaic" "$PREV/mosaic" "$CACHE/mix" "$PWD" "$VGT/nuclear.npz" "$ROOT/files" "$in"
stage astro_control "$VGT/nuclear.npz" "$ROOT/files"
stage joint_marker "$VGT/nuclear.npz"
stage joint_interaction "$VGT/nuclear.npz"
for t in *.tsv;do cmp "$t" "$code/$t" || echo "Mismatch $t";done
