#!/usr/bin/env bash
# All arguments describe synthetic sweeps. Use an empty, local scratch directory.
set -euo pipefail
cd "$(dirname "$0")"
out="${1:?supply an empty absolute scratch directory}"
if [[ $out != /* || -e $out/main.tsv ]];then echo "Need a new absolute scratch path" >&2;exit 2;fi
mkdir -p "$out"
cap() {
    if [[ ${CHECK_PREFIX:-0} == 1 ]];then echo 1;else echo "$1";fi
}
for program in veto timing inverse duration reserve rebuilt partial;do
    g++ -std=c++17 -O3 -march=native "$program.cpp" -o "$out/$program"
done
g++ -std=c++17 -O3 -march=native -DIR_FINE timing.cpp -o "$out/fine"
cd "$out"
./veto 0 "$(cap 2304)" 32768 .05 1 > main.tsv
./veto 0 "$(cap 384)" 32768 .025 2 > half.tsv
./timing main.tsv 0 "$(cap 2304)" 32768 4 > time.tsv
./timing main.tsv 0 "$(cap 384)" 65536 5 > timecheck.tsv
./fine main.tsv 0 "$(cap 192)" 16384 10 > fine.tsv
./inverse main.tsv 0 "$(cap 1152)" 16384 6 .05 > inverse_main.tsv
./inverse main.tsv 0 "$(cap 192)" 16384 7 .025 > inverse_check.tsv
for p in duration reserve;do
    "./$p" main.tsv inverse_main.tsv 0 "$(cap 576)" 8192 8 .1 0 > "${p}_main.tsv"
    "./$p" main.tsv inverse_main.tsv 0 "$(cap 192)" 8192 9 .05 0 > "${p}_half.tsv"
    "./$p" main.tsv inverse_main.tsv 0 "$(cap 192)" 8192 8 .1 1 > "${p}_alt.tsv"
done
for p in rebuilt partial;do
    for fit in 0 1;do
        "./$p" main.tsv inverse_main.tsv 0 "$(cap 192)" 8192 8 "$fit" > "${p}_${fit}.tsv"
    done
done
