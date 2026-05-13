"""Constants for maze directions, opposites, and colors."""

from typing import Dict, Tuple


DIR: Dict[str, Tuple[int, int, int]] = {
    "NORTH": (-1, 0, 1),
    "EAST": (0, 1, 2),
    "SOUTH": (1, 0, 4),
    "WEST": (0, -1, 8)
}


OPPOSITE: Dict[str, str] = {
    "NORTH": "SOUTH",
    "EAST": "WEST",
    "SOUTH": "NORTH",
    "WEST": "EAST"
}


COLORS: Dict[str, Tuple[int, int, int]] = {
    "BLUE": (0, 0, 255),
    "RED": (200, 0, 0),
    "GREEN": (0, 200, 0),
    "WHITE": (255, 255, 255),
    "YELLOW": (255, 255, 0)
}
