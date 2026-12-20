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

## Optional COPS source-packet reader

Use [`cops_packet_canary.py`](cops_packet_canary.py) only for explicitly source-aware tasks. It reads a small line window from an immutable Git blob; when an absolute path to a locally reviewed COPS v0.15.0 entry point is supplied, it compares COPS's raw bytes with direct Git. Any mismatch, nonzero exit, diagnostic, or timeout falls back to the direct Git bytes. If the direct read fails, it returns no partial excerpt. The metadata receipt goes to stderr, not the proof prompt.

```sh
python3 ResearchNotes/GordonGameSearch/cops_packet_canary.py \
  . 5be0d28fb8e49ff9b78a2dcad0e74c4a25b429f9 \
  ResearchNotes/CompletelyMobileConvexSegments/ordinary-octagon.md 3 5 \
  /absolute/path/to/reviewed-cops/cops.py
```

The pinned blob must be present locally. Omitting the optional COPS argument uses direct Git. Tested against two ranges of the Mansour note at `b992c79ee370cbc755a1eaff06001a0fd8d03827` (3–5 and 156–176), with successful COPS reads, a missing COPS entry point, and COPS disabled; all six outputs matched ordinary Git exactly. The first live source-aware geometry packet used 833 bytes (octagon note, lines 3–5) from the 13,467-byte blob and was accepted by the focused Lab worker on Dec. 20, 2026. This is adoption for one packet, not a global worker install or a benchmark of token savings. Preserve full source, proofs and raw checker logs. Never add these excerpts to a deliberately source-blind proof or independent review.
