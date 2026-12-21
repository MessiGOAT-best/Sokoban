"""Automatic grader for solver.py. Optional, and separate from the game (index.html).

Usage:
    python grader.py
"""

from __future__ import annotations

import time
from typing import Iterable, Tuple

from levels import LEVELS
import solver

DIRS = {
    "U": (-1, 0),
    "D": (1, 0),
    "L": (0, -1),
    "R": (0, 1),
}


def parse_level(grid: Iterable[str]):
    walls = set()
    goals = set()
    boxes = set()
    player = None

    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if ch == "#":
                walls.add((r, c))
            elif ch == ".":
                goals.add((r, c))
            elif ch == "$":
                boxes.add((r, c))
            elif ch == "*":
                boxes.add((r, c))
                goals.add((r, c))
            elif ch == "@":
                player = (r, c)
            elif ch == "+":
                player = (r, c)
                goals.add((r, c))

    if player is None:
        raise ValueError("The map has no player (@).")
    return walls, goals, boxes, player


def verify_solution(grid: Iterable[str], moves: str | None) -> Tuple[bool, str]:
    if not moves or not isinstance(moves, str):
        return False, "no solution (None or empty string)"

    walls, goals, boxes, player = parse_level(grid)

    for step, ch in enumerate(moves, start=1):
        if ch not in DIRS:
            return False, f"move {step}: invalid character '{ch}' (only U/D/L/R allowed)"
        dr, dc = DIRS[ch]
        nr, nc = player[0] + dr, player[1] + dc

        if (nr, nc) in walls:
            return False, f"move {step} ({ch}): hit a wall"

        if (nr, nc) in boxes:
            br, bc = nr + dr, nc + dc
            if (br, bc) in walls or (br, bc) in boxes:
                return False, f"move {step} ({ch}): box cannot be pushed"
            boxes.remove((nr, nc))
            boxes.add((br, bc))

        player = (nr, nc)

    if boxes == goals:
        return True, f"solved ({len(moves)} moves)"
    return False, f"not solved ({len(goals - boxes)} goals left)"


def main() -> None:
    passed = 0
    total = len(LEVELS)
    total_moves = 0

    print("=" * 60)
    print("Sokoban solver results")
    print("=" * 60)

    for lvl in LEVELS:
        start = time.perf_counter()
        try:
            moves = solver.solve(lvl["map"])
        except Exception as exc:
            elapsed = time.perf_counter() - start
            err_msg = f"exception: {exc}"
            print(f"[FAIL] {lvl['name']:<38} | {err_msg} ({elapsed:.3f}s)")
            continue
        elapsed = time.perf_counter() - start

        ok, msg = verify_solution(lvl["map"], moves)
        status = "PASS" if ok else "FAIL"
        if ok:
            passed += 1
            total_moves += len(moves)
        print(f"[{status}] {lvl['name']:<38} | {msg:<24} ({elapsed:.3f}s)")

    score = int(round((passed / total) * 100))
    print("-" * 60)
    print(f"Score: {score} / 100  (passed: {passed}/{total}, total moves: {total_moves})")
    print("=" * 60)


if __name__ == "__main__":
    main()
