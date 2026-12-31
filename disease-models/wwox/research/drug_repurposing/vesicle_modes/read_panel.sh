#!/usr/bin/env bash
# A single pass through six public cell-line libraries. No specimen-level data.
set -eu
project=$(cd "$(dirname "$0")" && pwd)
d="$CACHE/panel"
mkdir -p "$d"
cd "$d"
export PYTHONPATH=$project:$project/../vesicle_thiol:$project/../vesicle_reacidification:$project/../vesicle_loading
other="$project/../vesicle_reacidification"
if [ ! -e extension_archived_junctions.tsv ];then
 python3 "$project/new_panel.py" "$ROOT/files" "$RA" "$d" first
 g++ -O3 -Wall -Wextra -std=c++17 "$other/count.cpp" -lz -o "$d/count"
 "$d/count" "$d/words.txt" ref "$RA/cdna.99.gz" > "$d/valid.txt"
 python3 "$project/new_panel.py" "$ROOT/files" "$RA" "$d" second
fi
python3 "$project/resumable.py" "$d" "$other/runs.tsv" SRR1245354{0..5}
