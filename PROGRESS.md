# Sokoban Solver Progress Log

> This is the reference document for the **Lesson 8 (CLAUDE.md rules)** and **Lesson 6 (context management: continuing after `/clear`)** exercises.
> After each solver change, add the result of `python grader.py` to the table below.

## Scores

| Round | Change | Levels passed | Score | Total moves | Notes |
| --- | --- | --- | --- | --- | --- |
| 0 | Starter code (`max_states=80`) | 2 / 5 (Lv 1-2) | 40 | 9 | Workshop baseline |
| 1 | Higher search limit (`max_states=1_000_000`) + dead-square pruning | 5 / 5 (Lv 1-5) | 100 | 123 | BFS, fewest-move solutions |

## Next goals
- [ ] **Part 1 (Lesson 8, CLAUDE.md)**: pass Level 3 or higher (60+ points) + confirm rules are followed automatically
- [ ] **Part 2 (Lesson 6, context management)**: pass Levels 4-5 (100 points) + deadlock pruning and performance
- [ ] **Part 3 (Lesson 7, code review)**: `/diff` → `/clear` → `/code-review` → sort findings into three groups and refactor safely
