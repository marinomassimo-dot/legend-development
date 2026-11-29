#!/bin/bash
# usage: assemble.sh <case> <arm1> [arm2 ...]   (arms among B Aprime) ; copies into the task worktree folder
set -e
O=/home/desktop/.claude/jobs/eba07919/tmp/mdt_arms
W=/home/desktop/legend-development/.claude/worktrees/sci_bm_20261129
F=$W/disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/mdt_five_case_arms_sci_20261129
c=$1; shift; mkdir -p $F/$c
for arm in "$@"; do for role in producer verifier; do
  [ $role = producer ] && dst=${arm}_producer_dossier.md || dst=${arm}_verifier_table.md
  cp $O/${c}_${arm}_${role}_out.md $F/$c/$dst; cp $O/${c}_${arm}_${role}_brief.md $F/$c/brief_${arm}_${role}.md
done; done
cp $O/make_brief.py $O/tokens.py $O/assemble.sh $F/shared/ 2>/dev/null || true
python3 $O/tokens.py 2>/dev/null > $F/TOKENS_TOTAL.tsv
for k in $(cut -f1 $F/TOKENS_TOTAL.tsv | sort -u | grep -v -e '^case$'); do awk -F'\t' -v c=$k 'NR==1||$1==c' $F/TOKENS_TOTAL.tsv > $F/$k/TOKENS.tsv; done
$O/sanitize.sh $F
rm -f $F/shared/assemble.sh
