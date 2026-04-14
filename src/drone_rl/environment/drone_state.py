"""DroneState — lightweight dataclass tracking the drone's in-episode status."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class DroneState:
    """Mutable snapshot of the drone's current position and episode status."""

    row: int
    col: int
    done: bool = False
    truncated: bool = False  # True when max_steps exceeded (not a terminal cell)
    total_reward: float = 0.0
    steps: int = 0

    # ── Derived properties ────────────────────────────────────────────────────

    @property
    def position(self) -> tuple[int, int]:
        """Current (row, col) tuple."""
        return (self.row, self.col)

    def to_flat_index(self, num_cols: int) -> int:
        """Convert 2-D position to flat Q-Table state index."""
        return self.row * num_cols + self.col

    # ── Mutation helpers ──────────────────────────────────────────────────────

    def move_to(self, row: int, col: int) -> None:
        """Update position without touching other fields."""
        self.row = row
        self.col = col

    def add_reward(self, reward: float) -> None:
        """Accumulate reward and increment step counter."""
        self.total_reward += reward
        self.steps += 1

    def finish(self, *, truncated: bool = False) -> None:
        """Mark this episode as finished."""
        self.done = True
        self.truncated = truncated

    # ── Factory ───────────────────────────────────────────────────────────────

    @classmethod
    def at(cls, row: int, col: int) -> DroneState:
        """Create a fresh DroneState at the given start position."""
        return cls(row=row, col=col)
