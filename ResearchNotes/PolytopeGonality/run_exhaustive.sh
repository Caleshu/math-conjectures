#!/bin/sh
# Exhaustive lower-bound runs: for each (graph, D), show that no divisor of degree D has positive rank,
# so the gonality is at least D+1. Each run is split into two chunks for two cores.
# Run from this folder after: gcc -O3 -march=native -o gk gk.c -lm
# Total time on two cores: about 2.5 hours.
GK=${GK:-./gk}
mkdir -p logs
for job in truncated_cube:5 truncated_cuboctahedron:7 snub_cube:15 truncated_icosahedron:9 truncated_dodecahedron:9; do
  g=${job%%:*}; d=${job##*:}
  $GK graphs/$g.txt exh $d 2 0 > logs/exh_${g}_d${d}_chunk0.log &
  $GK graphs/$g.txt exh $d 2 1 > logs/exh_${g}_d${d}_chunk1.log &
  wait
  echo "$g d=$d: $(cat logs/exh_${g}_d${d}_chunk*.log | tr '\n' ' ')"
done
