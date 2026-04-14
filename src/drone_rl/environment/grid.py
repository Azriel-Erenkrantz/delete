"""Grid — 2-D state space for the drone navigation environment."""

from __future__ import annotations

from typing import TYPE_CHECKING

from drone_rl.constants import ACTION_DELTAS, NUM_ACTIONS
from drone_rl.environment.cell import CellType
from drone_rl.environment.drone_state import DroneState

if TYPE_CHECKING:
    pass


class Grid:
    """Manage cell types, state transitions, and reward emission."""

    def __init__(
        self,
        rows: int,
        cols: int,
        rewards: dict[str, float],
        max_steps: int = 200,
    ) -> None:
        """Initialise a *rows* × *cols* grid filled with EMPTY cells."""
        self._rows = rows
        self._cols = cols
        self._rewards = rewards
        self._max_steps = max_steps
        self._cells: list[list[CellType]] = [
            [CellType.EMPTY] * cols for _ in range(rows)
        ]
        self._start: tuple[int, int] = (0, 0)
        self._goal: tuple[int, int] = (rows - 1, cols - 1)
        self._state: DroneState = DroneState.at(*self._start)

    # ── Properties ────────────────────────────────────────────────────────────

    @property
    def rows(self) -> int:
        """Number of rows."""
        return self._rows

    @property
    def cols(self) -> int:
        """Number of columns."""
        return self._cols

    @property
    def num_states(self) -> int:
        """Total number of grid states."""
        return self._rows * self._cols

    @property
    def num_actions(self) -> int:
        """Number of discrete actions."""
        return NUM_ACTIONS

    @property
    def state(self) -> DroneState:
        """Current drone state (read-only snapshot reference)."""
        return self._state

    # ── Cell access ───────────────────────────────────────────────────────────

    def get_cell(self, row: int, col: int) -> CellType:
        """Return cell type at *(row, col)*."""
        return self._cells[row][col]

    def set_cell(self, row: int, col: int, cell_type: CellType) -> None:
        """Set cell type and update start/goal trackers when needed."""
        if cell_type is CellType.START:
            self._clear_type(CellType.START)
            self._start = (row, col)
        elif cell_type is CellType.GOAL:
            self._clear_type(CellType.GOAL)
            self._goal = (row, col)
        self._cells[row][col] = cell_type

    def cycle_cell(self, row: int, col: int) -> None:
        """Advance cell at *(row, col)* to the next type in the editor cycle."""
        self.set_cell(row, col, self._cells[row][col].next_type())

    # ── Episode control ───────────────────────────────────────────────────────

    def reset(self) -> DroneState:
        """Reset drone to start position; return fresh DroneState."""
        self._state = DroneState.at(*self._start)
        return self._state

    def step(self, action: int) -> tuple[int, float, bool]:
        """Apply *action*; return (next_state_index, reward, done)."""
        dr, dc = ACTION_DELTAS[action]
        nr, nc = self._state.row + dr, self._state.col + dc

        if not self._in_bounds(nr, nc) or self._cells[nr][nc].blocks_movement:
            reward = self._rewards.get("wall_hit", -1.0)
            self._state.add_reward(reward)
            if self._state.steps >= self._max_steps:
                self._state.finish(truncated=True)
            return self._state.to_flat_index(self._cols), reward, self._state.done

        self._state.move_to(nr, nc)
        cell = self._cells[nr][nc]
        reward = self._cell_reward(cell)
        self._state.add_reward(reward)

        if cell.is_terminal or self._state.steps >= self._max_steps:
            self._state.finish(truncated=self._state.steps >= self._max_steps)

        return self._state.to_flat_index(self._cols), reward, self._state.done

    # ── Helpers ───────────────────────────────────────────────────────────────

    def _in_bounds(self, row: int, col: int) -> bool:
        return 0 <= row < self._rows and 0 <= col < self._cols

    def _cell_reward(self, cell: CellType) -> float:
        mapping = {
            CellType.GOAL: self._rewards.get("goal", 10.0),
            CellType.TRAP: self._rewards.get("trap", -100.0),
            CellType.WIND: self._rewards.get("wind", -2.0),
        }
        return mapping.get(cell, self._rewards.get("step", -1.0))

    def _clear_type(self, cell_type: CellType) -> None:
        for r in range(self._rows):
            for c in range(self._cols):
                if self._cells[r][c] is cell_type:
                    self._cells[r][c] = CellType.EMPTY
