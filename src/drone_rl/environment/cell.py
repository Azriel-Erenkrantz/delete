"""CellType enum and its associated reward/behaviour metadata."""

from __future__ import annotations

from enum import Enum

# Editor cycle order — defined at module level to avoid Enum metaclass confusion
_CELL_CYCLE: list[str] = ["EMPTY", "BUILDING", "TRAP", "WIND", "GOAL", "START"]


class CellType(Enum):
    """All possible cell types on the drone navigation grid."""

    EMPTY = "empty"
    START = "start"
    GOAL = "goal"
    BUILDING = "building"
    TRAP = "trap"
    WIND = "wind"

    # ── Convenience queries ───────────────────────────────────────────────────

    @property
    def is_terminal(self) -> bool:
        """True if entering this cell ends the episode."""
        return self in (CellType.GOAL, CellType.TRAP)

    @property
    def is_passable(self) -> bool:
        """True if the drone is allowed to enter this cell."""
        return self is not CellType.BUILDING

    @property
    def blocks_movement(self) -> bool:
        """True if the drone cannot physically enter this cell."""
        return self is CellType.BUILDING

    # ── Cycling for GUI editor ────────────────────────────────────────────────

    def next_type(self) -> CellType:
        """Return the next cell type in the editor cycle."""
        idx = _CELL_CYCLE.index(self.name)
        return CellType[_CELL_CYCLE[(idx + 1) % len(_CELL_CYCLE)]]
