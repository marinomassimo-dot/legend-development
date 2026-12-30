#!/usr/bin/env bash
# Run in a checkout with the public input cache described in README. Does not write into the checkout.
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
B=$(realpath "$1")
O=$(mktemp -d "${TMPDIR:-/tmp}/charge.XXXXXXXX")
cd "$(dirname "$0")"
F=$PWD
ROOT=$(git rev-parse --show-toplevel)
M="$B/mosaic"
N="$B/neural"
echo "Replay $O"
date -u
(cd "$N";sha256sum --quiet -c "$F/map.sha256")
(cd "$M";for p in flags mosaic subunit;do sha256sum --quiet -c "$F/$p.sha256";done)
(cd "$B";sha256sum --quiet -c "$F/pump.sha256" "$F/pump_gtf.sha256")
for s in coordinates paths models; do echo "$s"; python3 -B "$s.py" "$N" "$O";done
python3 -B isoforms.py extract "$N" "$O"
python3 -B isoforms.py replay "$O" "$O"
python3 -B long.py "$O"
date -u
for s in footprints paired strata subunit_mosaic;do echo "$s";python3 -B "$s.py" "$M" "$O";date -u;done
python3 -B subunits.py "$B/mixed" "$O"
python3 -B transfer.py
for s in optical late selection kinetics voltage tail tail_check check_bounds;do echo "$s";python3 -B "$s.py" "$B" "$O";date -u;done
python3 -B check_transfer.py "$B" "$O" "$ROOT"
n=0
for t in *.tsv map.sha256 pump.sha256 pump_gtf.sha256;do
    cmp "$t" "$O/$t"
    n=$((n+1))
done
echo "$n tables and digests matched"
date -u
mkdir "$O/context"
python3 -B context.py "$B" "$O/context"
for t in context/*.tsv;do cmp "$t" "$O/$t";done
echo "Context extension matched"
mkdir "$O/regulator"
python3 -B regulator.py "$M" "$O/regulator"
for t in regulator/*.tsv;do cmp "$t" "$O/$t";done
echo "Regulator extension matched"
mkdir "$O/margins"
python3 -B margins.py "$B" "$O/margins"
cmp margins/duration.tsv "$O/margins/duration.tsv"
echo "Margins matched"
