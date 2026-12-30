#!/usr/bin/env bash
# Regenerate numerical outputs from public input caches in a new scratch directory.
set -eu
V=$(cd "$(dirname "$0")" && pwd)
WT=$(git -C "$V" rev-parse --show-toplevel)
: "${CACHE:?}" "${FLY:?}" "${ALT:?}" "${PREV:?}" "${ROOT:?}" "${VGAT:?}"
OLD=$(cd "$V/../vesicle_reacidification" && pwd)
VL=$(cd "$V/../vesicle_loading" && pwd)
pr=$PREV
prev=$VGAT
export PYTHONPATH=$V:$OLD:$VL:$WT/framework/scripts:$OLD/../../axonal_reserve_20261225
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
job=$(mktemp -d "$CACHE/verify.XXXXX")
echo "$job"
D="$job/scratch"
mkdir -p "$D" "$job/project"
for v in "$CACHE"/{site_all.csv,All_*.xlsx,timingLibrary.txt,pep.*.gz,pdb,mmc*.xlsx,SampleAnnotation.xlsx,blood*.gz,mosaic,prot.json,P07203.json,P32119.json,Q9BZJ4-2.json,P48637.json};do test -e "$v" && ln -sfn "$v" "$D/";done
ln -sfn "$OLD" "$job/vesicle_reacidification"
ln -sfn "$VL" "$job/vesicle_loading"
cd "$job/project"
go(){ date -u "+%T $1"; python3 "$V/$1.py" "${@:2}"; }
for i in access native identity bounds catalytic ranges sorted_reference mouse_data compare specificity coding_paths carrier sentinels erythroid cells perturb paired relabel empirical specificity_pair juvenile leverage contrast capacity common_pv divergence third feature_keys visibility offsite condition_bounds event_bound event_control peptide_bridge identifiability coverage_cost substrate;do
 case $i in
 access) go access "$CACHE/p17_summary.json";;
 bounds|ranges|sentinels|capacity|condition_bounds|event_bound|identifiability|coverage_cost) go "$i";;
 carrier|erythroid|mouse_data) go "$i" "$ROOT/files" "$D";;
 coding_paths) go "$i" "$ROOT/files" "$pr" "$D";;
 cells) go cells "$prev/mosaic" "$D";go cells "$prev/mosaic" "$D" --all;;
 relabel) go relabel "$D" 20000 270655;;
 divergence) go divergence "$D" 20000 31260;;
 juvenile) go juvenile "$prev";;
 leverage) go leverage "$D" "$prev";;
 contrast) go contrast "$prev";;
 feature_keys) go feature_keys "$D";cmp "$D/words.txt" "$CACHE/words.txt";g++ -O3 -Wall -Wextra -std=c++17 "$OLD"/count.cpp -lz -o "$D/count";"$D/count" "$D/words.txt" ref "$pr/cdna.99.gz" > "$D/valid.txt";cmp "$CACHE/valid.txt" "$D/valid.txt";go feature_keys "$D";;
 offsite) go offsite "$D" "$pr/cdna.99.gz";;
 event_control) go event_control "$pr";;
 substrate) go substrate "$FLY" "$ALT" "$D/substrate";;
 *) go "$i" "$D";;
 esac
done
go fly_redox "$FLY"
go fly_x "$FLY"
go mammalian "$ROOT/files"
go respiration "$CACHE/cln.xlsx"
go verified_counts "$CACHE" "$OLD"/runs.tsv
go human_recount "$CACHE"
go human_junction
go fly_keys "$FLY" "$D/heads" "$D/count"
cmp "$CACHE/heads/valid" "$D/heads/valid"
go mixture "$ROOT/files"
go common_signals "$FLY"
go coelution "$D/substrate" "$FLY"
go challenge "$FLY" "$PREV/fly.zip"
go ion_neighbors "$FLY" "$ALT" "$D/neighbors"
go empirical_ions "$FLY" "$D/neighbors"
go ion_search "$FLY" "$D/neighbors"
go joint_modes "$FLY" "$D/neighbors" "$PREV/fly.zip"
go diversion "$VGAT/mosaic" "$D"
go ox_challenge "$D" 50000
go synapse_scale "$CACHE/g6.pdf"
go slice_check "$CACHE/v1d.xlsx"
go v1_support "$FLY" "$D"
for x in FG HI JK; do go fly_result "$FLY" "$CACHE/heads" "$x"; done
go pump_curve "$CACHE/v1d.xlsx"
go shaft "$ROOT/files" "$CACHE/v1d.xlsx" "$D"
go shaft_screen "$VGAT/mosaic" "$D"
go shaft_balance "$D"
go shaft_fly "$FLY" "$D/mates" "$D/count" prepare
cmp "$D/mates/valid" "$CACHE/mates/valid"
go shaft_geometry "$D"
go shaft_iso "$D" "$PREV" "$ROOT/files"
go portfolio "$WT"
go source_checks "$CACHE/v1d.xlsx"
go shaft_young "$VGAT"
go shaft_null "$D" 50000 301246
go shaft_fly "$FLY" "$CACHE/mates" "$D/count" summary
go mate_test
go path_test "$D"
go duty "$CACHE/modes.xlsx"
go own_target "$D"
go visibility_pv "$D"
python3 "$V/contrast_plot.py" > "$job/contrast.svg"
cmp "$job/contrast.svg" "$V/contrast.svg"
failed=0
for f in "$V"/*.tsv;do cmp -s "$f" "${f##*/}" || { echo "Missing or different ${f##*/}";failed=1; };done
for f in *.tsv;do test -f "$V/$f" || { echo "Unlisted $f";failed=1; };done
echo "Tables checked: $(ls *.tsv | wc -l)"
exit "$failed"
