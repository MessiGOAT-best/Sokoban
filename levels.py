"""Sokoban puzzle maps (5 levels), used by grader.py. index.html has its own copy.

Symbols:
  # : Wall
  @ : Player
  + : Player on goal
  $ : Box
  * : Box on goal
  . : Goal
    : Floor

Note: the workshop rules say not to change the maps in this file.
"""

LEVELS = [
    {
        "id": 1,
        "name": "Level 1 - Straight Push",
        "map": [
            "#######",
            "#@ $ .#",
            "#######",
        ],
    },
    {
        "id": 2,
        "name": "Level 2 - Around the Corner",
        "map": [
            "######",
            "#@   #",
            "#  $ #",
            "#   .#",
            "######",
        ],
    },
    {
        "id": 3,
        "name": "Level 3 - Two-Box Detour",
        "map": [
            "########",
            "#   .  #",
            "# #$#  #",
            "# . $@ #",
            "#  ##  #",
            "#      #",
            "########",
        ],
    },
    {
        "id": 4,
        "name": "Level 4 - Tight Warehouse",
        "map": [
            "########",
            "# .  . #",
            "# $  $ #",
            "# # ## #",
            "#   $  #",
            "#  @.  #",
            "#      #",
            "########",
        ],
    },
    {
        "id": 5,
        "name": "Level 5 - Three Boxes and Corner Traps",
        "map": [
            "#########",
            "#  . .  #",
            "#  $ $  #",
            "# ## ## #",
            "#  $ @  #",
            "#   .   #",
            "#       #",
            "#########",
        ],
    },
]
