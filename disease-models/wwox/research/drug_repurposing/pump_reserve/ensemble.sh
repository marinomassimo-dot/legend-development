#!/usr/bin/env bash
# Run with a fresh external scratch directory. Requires Python with scipy/numpy.
set -eu
export OPENBLAS_NUM_THREADS=1
for law in 0 1 2
do
  m=7
  if [ "$law" = 0 ]; then m=10; fi
  for s in 0 1 2 3 4 5 6 7
  do
    python3 -B dynamics.py "$1" "$s" "$m" "$law"
  done
done
