#!/bin/sh
# Re-runs the four recomputes of ADV-508 Part B. Usage: sh run_all_recomputes.sh <repo root> [<checkout holding files/geo>]
# Output of the run of 2026-12-05 is in LOG_recompute.txt. Read-only: nothing is written outside stdout.
ROOT="$1"; FILES="${2:-$1}"
DR="$ROOT/disease-models/wwox/research/drug_repurposing"
K="$DR/perampanel_kainate_20261123/results"
echo "# recompute_iso.py on perampanel_kainate_20261123/results/isoforms.tsv (all library rows)"
python3 -I recompute_iso.py "$K/isoforms.tsv"
echo
echo "# recompute_combined.py (leave-one-out x adversarial reassignment, neuronal_hippocampus)"
python3 -I recompute_combined.py "$K/isoforms.tsv"
echo
echo "# recompute_raw_tpm.py: held GEO TPM table of series GSE158681 (hippocampus), the 11 Grik1 transcripts of cassette_map.tsv"
python3 -I recompute_raw_tpm.py "$K/cassette_map.tsv" "$FILES/files/geo/GSE158681/GSE158681_Wwox_mutant_Hippo_RNA_TPM_Table.txt.gz"
echo
echo "# recompute_ratio.py on the ADV-467 long table (all 700 value rows)"
python3 -I recompute_ratio.py "$DR/advisor_pilot_20261113/brainstorm_20261116/adv467_mdt26_kainate_verification_sci_20261204/out/long_values.tsv"
