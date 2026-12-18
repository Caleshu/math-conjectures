#!/usr/bin/env python3
"""Verify an absolute-coordinate strategy for the cyclic Gordon game.

CSV rows (optional header):
    visited_mask,used_mask,current_residue,chosen_difference

Use integer masks in decimal or 0x notation. Bit x stands for residue x.
Only give moves for the claimed winner; this tool explores all opponent replies.
Use --after-one only for a prime modulus. This checks the position directly
after White moves from 0 to 1, which represents every opening by scaling.
"""
import argparse
import csv
from functools import lru_cache
from math import isqrt


def prime(p):
    return p >= 2 and all(p % x for x in range(2, isqrt(p) + 1))


def read_moves(path, p):
    moves = {}
    all_bits = (1 << p) - 1
    with open(path, newline="") as stream:
        for line, row in enumerate(csv.reader(stream), 1):
            if not row or row[0].startswith("#"):
                continue
            if row == ["visited_mask", "used_mask", "current_residue", "chosen_difference"]:
                continue
            try:
                a, b, x, step = (int(s.strip(), 0) for s in row)
            except ValueError as exc:
                raise ValueError(f"line {line}: expected four integers") from exc
            if not (0 <= a <= all_bits and 0 <= b <= all_bits and 0 <= x < p and 0 < step < p):
                raise ValueError(f"line {line}: out-of-range value")
            if not (a & 1 and not (b & 1) and a & (1 << x) and a.bit_count() == b.bit_count() + 1):
                raise ValueError(f"line {line}: inconsistent absolute state")
            key = a, b, x
            if key in moves and moves[key] != step:
                raise ValueError(f"line {line}: conflicting moves for the same state")
            moves[key] = step
    return moves


def verify(p, winner, moves, after_one=False):
    if p < 2 or (after_one and not prime(p)):
        raise ValueError("invalid order, or --after-one used with a nonprime order")
    reached = 0

    @lru_cache(maxsize=None)
    def check(visited, used, tip):
        nonlocal reached
        reached += 1
        parity = (visited.bit_count() - 1) % 2
        side = "White" if parity == 0 else "Black"
        legal = {}
        for step in range(1, p):
            dest = (tip + step) % p
            if not ((visited >> dest) & 1 or (used >> step) & 1):
                legal[step] = dest
        if not legal:
            if side == winner:
                raise ValueError(f"claimed winner has no move at {(visited, used, tip)}")
            return
        if side == winner:
            step = moves.get((visited, used, tip))
            if step not in legal:
                raise ValueError(f"missing or illegal strategy move at {(visited, used, tip)}")
            legal = {step: legal[step]}
        for step, dest in legal.items():
            check(visited | (1 << dest), used | (1 << step), dest)

    check(*((3, 2, 1) if after_one else (1, 0, 0)))
    return reached


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("order", type=int)
    p.add_argument("winner", choices=["White", "Black"])
    p.add_argument("strategy")
    p.add_argument("--after-one", action="store_true")
    a = p.parse_args()
    try:
        n = verify(a.order, a.winner, read_moves(a.strategy, a.order), a.after_one)
    except ValueError as exc:
        p.exit(1, f"INVALID: {exc}\n")
    print(f"VERIFIED: {a.winner} wins at order {a.order}; {n} distinct states replayed.")


if __name__ == "__main__":
    main()

