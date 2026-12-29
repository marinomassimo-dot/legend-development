#!/usr/bin/env bash
set -eu
export OPENBLAS_NUM_THREADS=1
for s in 0 1 2 3 4 5 6 7
do
  python3 -B substitute.py "$1" "$s"
done
