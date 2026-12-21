"""Sokoban solver (used only by grader.py; the game never calls it).

Breadth-first search over (player position, box positions), so solutions use the
fewest possible moves. Squares from which a box can never reach a goal are
computed up front and pruned.
"""

from __future__ import annotations

from collections import deque
from typing import Iterable, Optional

DIRS = [
    ("U", -1, 0),
    ("D", 1, 0),
    ("L", 0, -1),
    ("R", 0, 1),
]


def parse_map(grid: Iterable[str]):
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

    return walls, frozenset(goals), frozenset(boxes), player


def find_live_squares(walls, goals):
    """Return the squares from which a box can be pushed to some goal.

    Found by pulling a box backwards from each goal, ignoring other boxes.
    Any floor square not in the result is a deadlock.
    """
    max_r = max((r for r, _ in walls), default=0)
    max_c = max((c for _, c in walls), default=0)

    def is_floor(r, c):
        return 0 <= r <= max_r and 0 <= c <= max_c and (r, c) not in walls

    live = set(goals)
    queue = deque(goals)
    while queue:
        r, c = queue.popleft()
        for _, dr, dc in DIRS:
            prev = (r - dr, c - dc)
            # To push a box from prev to (r, c), the player must stand behind prev.
            if prev not in live and is_floor(*prev) and is_floor(r - 2 * dr, c - 2 * dc):
                live.add(prev)
                queue.append(prev)
    return live


def solve(grid: Iterable[str], max_states: int = 1_000_000) -> Optional[str]:
    """Return a solution as a string of U/D/L/R moves, or None if none is found.
    """
    walls, goals, boxes, player = parse_map(grid)
    if player is None:
        return None

    live = find_live_squares(walls, goals)
    start = (player, boxes)
    queue = deque([(player, boxes, "")])
    visited = {start}
    explored = 0

    while queue and explored < max_states:
        pos, cur_boxes, path = queue.popleft()
        explored += 1

        if cur_boxes == goals:
            return path

        for move, dr, dc in DIRS:
            nr, nc = pos[0] + dr, pos[1] + dc
            if (nr, nc) in walls:
                continue

            if (nr, nc) in cur_boxes:
                br, bc = nr + dr, nc + dc
                if (br, bc) not in live or (br, bc) in cur_boxes:
                    continue
                next_boxes = (cur_boxes - {(nr, nc)}) | {(br, bc)}
            else:
                next_boxes = cur_boxes

            state = ((nr, nc), next_boxes)
            if state not in visited:
                visited.add(state)
                queue.append(((nr, nc), next_boxes, path + move))

    return None
