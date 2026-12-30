#!/usr/bin/env bash
# Run in a new copy of this directory in the same relative tree, with public inputs prepared.
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
root=$(realpath "${1:?Checkout with the public source files}")
cache=$(realpath "${2:?Writable private scratch with mosaic and images}")
pair=$(realpath "${3:?Mouse pairs npz}")
block="$cache/mosaic/block.npz"
run_table() {
    local script="$1"
    shift
    date -u "+%T $script"
    python3 "$script.py" "$@"
}
run_table tissue "$root/files"
run_table sensitivity
run_table influence
run_table neighbors "$root/files"
run_table extract "$cache/mosaic"
run_table match "$block"
run_table lineage "$block"
run_table census "$block" "$cache"
run_table calibrate "$cache"
run_table discriminate "$cache" 19999
run_table extract "$cache/mosaic" --classes
run_table cellclass "$cache"
run_table figure "$cache"
run_table waveform "$cache"
run_table envelope "$cache"
run_table geometry
run_table tissue "$root/files" --routes
run_table extract "$cache/mosaic" --classes --routes
run_table pooled "$root"
run_table routechecks "$cache"
run_table capture "$root"
run_table matrix "$root" "$cache"
run_table nuclear_balance "$cache"
run_table partial "$root/files"
run_table commonsector "$root/files"
run_table crossgene "$root/files"
run_table pumpguide "$cache"
run_table assembly "$cache" "$root/files"
run_table assignment "$root/files"
run_table extract "$cache/mosaic" --factors
run_table factors "$cache"
run_table factor_stability "$cache"
run_table speed "$pair"
run_table recovery "$pair" "$cache" 2048
run_table ratesummary "$cache" 2048
run_table conditional "$pair" "$cache"
run_table uptake
run_table cotransmit "$cache"
run_table local_atp "$root/files" "$cache"
run_table pkmcheck "$root/files"
run_table traffic "$cache" "$root/files"
run_table entry "$cache" "$root"
run_table recycle "$cache"
run_table gatecheck "$cache"
run_table joint "$cache"
run_table uncoat "$cache"
run_table discharge
run_table review
