#!/usr/bin/env bash
# Start with the derived public recording caches in A, SYNDB and STEIN. See reproduction.md.
set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
f="$(cd "$(dirname "$0")" && pwd)"
export PYTHONPATH="$f:$f/../protection_activation_recovery:$f/../inhibitory_window_20261231:${PYTHONPATH:-}"
: "${A:?}" "${SYNDB:?}" "${STEIN:?}" "${1:?Pass a new output directory}"
mkdir -p "$1"
out="$(cd "$1" && pwd)"
test "$f" != "$out"
run() { local script="$1"; shift; printf '%s %s\n' "$(date -u +%T)" "$script"; python3 -B "$f/$script.py" "$@"; }
run roster "$out/roster.tsv"
run reserve "$out/reserve.tsv"
run crossed "$out/crossed.tsv"
run spikes "$out"
for s in describe ranks transfer conditional; do run "$s" "$out"; done
for s in weak_check weak weak_alt; do run "$s" "$STEIN" "$out"; done
run mouse "$out"
for n in 8 16; do run identify "$out" "$n"; done
run held "$out"
for n in 8 16; do
    run contexts "$out" "$n"
    run temporal "$out" "$n" collect build
    run rarefy "$out" "$n" 256 collect build
done
run transfer_eval "$out"
run quad "$out"
run pilot "$out"
run waves "$out/kernel.tsv"
run detect "$out"
run calibration "$out" pilot
run calibration "$out" full
for s in flags route required double clean other; do run "$s" "$out"; done
run plant "$out" collect build
run burden "$out"
for s in neighbor_overlap interval sequence return_input diagonal bracket; do run "$s" "$out"; done
run exception "$out"
run capture "${NUC:?}" "$out"
run lineage "$NUC" "$out"
run transfer_bound "$out"
run subfield "${HIP:?}" "$NUC" "$out"
run regions "$HIP" "$NUC" "$out"
run transfer_a1 "${BULK:?}" "${P47:?}" "$out"
cd "$out"
run choices "${OLD:?}"
run amount
run ordinals "$BULK"
run mixture_bound
run mixture_fit
run variance 1024
run partners "$BULK" "$P47" "${ISO:?}" "$out"
run shortgb "$BULK" "${ASSETS:?}/rat.embl"
run long_forms "$ASSETS/long"
run termination "$ASSETS/long" "$ASSETS/m17.json" "$BULK"
run long_units "${JOG:?}"
run redistribute "$BULK"
run rel116 "$BULK" "$ASSETS"
run extension "$BULK" "$ASSETS"
run longer "$BULK"
run locations "$HIP" "$NUC" "$out"
run inhib "$NUC" "$out"
run isochronous
run isotable "$ISO"
run isoanchors
run iso_domain "$ISO" "$ASSETS/Q9UBS5.json"
run quiet
run voltage "$out"
run timeaxis "$out"
run voltage_order "$out"
run startsites "${CTSS:?}" "$ISO" "$ASSETS" "$out"
run offsets "$CTSS" "$ISO"
run starts_cds "$ISO"
run third "$out"
run relay "$out"
run latepath "$out"
run relayvolt "$out"
run relaytime "$out"
run train "$out"
run decay "$out"
run adenosine
run evidence_audit
run linked "${LINK:?}"
run portfolio
run age "${MATURE:?}" "$ISO"
run age_pairs_all "$MATURE" "$ISO" "$BULK"
run age_split "$MATURE" "$ISO" "$BULK"
run transfer_split
run age_capture "$NUC"
run age_span "$NUC" "$BULK" "$HIP"
run local_overlap "${GROUPCACHE:?}"
run response_shape
run availability "$NUC"
run availability_zone "$HIP" "$NUC"
run kinase "$BULK" "${ADKREF:?}"
run kinase_test "$BULK"
run kinase_human "${EARLY:?}" "$ISO"
run tonic
run kinase_ref "$BULK"
run decision_test
