#!/usr/bin/env bash
# No recordings are generated or edited. These are synthetic visibility challenges.
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
cache=$(realpath "${1:?Dedicated empty model directory}")
python3 models.py "$cache" calibrate
python3 models.py "$cache" 128 5
python3 summarize.py "$cache" 128 5
python3 compensation.py "$cache" 128
python3 alignment.py "$cache" 128
python3 alignsummary.py "$cache" 128
