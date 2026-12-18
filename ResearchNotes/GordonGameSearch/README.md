# Exact, resumable Gordon game search

This runner tests Isbell's conjecture at a specific prime, using the normal-play convention of [Tong Niu, §1.1](https://arxiv.org/html/2612.15582v1#S1.SS1). It starts with White's first move normalized to 1. Every other opening is equivalent by multiplying all residues by a nonzero scalar. The subgame state keeps the set of visited residues relative to the current position and the set of used directed differences. In these coordinates a legal step is a nonzero bit missing from both masks. After taking it, rotate the visited mask to put the new tip at 0 and mark the step used. Each move increases the visited-set size, so exact negamax on the state gives the winner. Reflection and other scaling symmetries do not change this value.

A time-capped search exits with status 75 and saves the pending search path and exact memo entries. Re-run with the same modulus, table size, symmetry mode, ordering and checkpoint file to continue. Resume is designed for clean stops and incompatible options are checked; do not treat abrupt power loss as a verified checkpoint. Parallel jobs must use separate paths; the solver locks its own file. The memo table never accepts partial results or keys identified only by hash. A finished value should be accompanied by an independently replayed winning strategy before it is published as a new result.

## Reproduce the order-23 baseline

```sh
cc -O3 -std=c11 -o gordon gordon.c
./gordon 23 25 p23.chk 1 2
# Expected: exit 75 (paused). Same arguments except for the time allowance:
./gordon 23 25 p23.chk 300 2
cc -O3 -std=c11 -o gordon_export gordon_export.c
cp p23.chk p23-export.chk
./gordon_export 23 25 p23-export.chk 2 p23-strategy.csv 24
python3 verify_gordon_strategy.py 23 Black p23-strategy.csv --after-one
```

Observed independently verified baseline: Black at 23, with 4,966,616 replayed states. The solver also reproduced earlier prime results at 7, 11, 13, 17 and 19. The order-29 search uses `./gordon 29 27 p29.chk 300 2` (roughly 1 GiB for the checkpoint); no order-29 verdict is claimed here. If Black wins at 29, that would check one prime. If White wins, that single prime would disprove the all-primes conjecture.

## Make later runs self-contained

```sh
python3 render_proof_job.py gordon-29.json
```

The template carries the exact statement, definitions, known results, stopping condition, and a resume checkpoint. A model worker should return a proof, a replayable witness, or a precise partial record, not an invented file operation. For compute-heavy questions, keep actual solver checkpoints outside the prompt and feed the next run only the verified findings and useful frontier. Do not blindly retry server failures or pay to rediscover a prior solution.
