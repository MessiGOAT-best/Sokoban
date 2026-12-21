# 📦 Sokoban

A five-level puzzle game. Push every box onto a gold goal.

<img src="screenshot.png" alt="Sokoban gameplay" width="420">

## Play

**Play online: https://messigoat-best.github.io/Sokoban/**

<img src="assets/qr.png" alt="QR code for the game" width="160">

Scan the QR code with your phone, or open `index.html` locally in a browser. No server, install or login is needed. It fits computers and phones, upright or sideways.

## Rules

- You can push boxes, but not pull them.
- You can push only one box at a time.
- A level is clear when every box is on a goal.
- Clear all five levels, in any order, to see the game complete screen.

![The five levels](assets/stages.png)

## Controls

| Action | Keyboard | Phone |
| --- | --- | --- |
| Move | Arrow keys or WASD | On-screen arrows, or swipe on the board |
| Undo | Z | Undo button |
| Restart the level | R | Restart button |

The 🔊 button turns the sound off and on.

## Saved progress

Your browser saves each level after every move: your position, whether you cleared it, and your best move count (localStorage). "Erase progress" on the start page resets it.

## Other files

These are left over from the solver workshop. The game does not use them.

- `solver.py`, `grader.py`, `levels.py`, `PROGRESS.md`: an automatic solver, its grader (`python3 grader.py`), its maps and its score log
- `play.py`: a shortcut that opens `index.html`
