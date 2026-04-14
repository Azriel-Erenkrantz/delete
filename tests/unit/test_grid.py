"""Unit tests for the Grid environment."""

import pytest

from drone_rl.constants import ACTION_DOWN, ACTION_RIGHT, ACTION_UP
from drone_rl.environment.cell import CellType
from drone_rl.environment.grid import Grid

REWARDS = {
    "step": -1.0, "goal": 10.0, "trap": -100.0, "wall_hit": -1.0, "wind": -2.0
}


@pytest.fixture
def g() -> Grid:
    grid = Grid(4, 4, REWARDS, max_steps=20)
    grid.set_cell(0, 0, CellType.START)
    grid.set_cell(3, 3, CellType.GOAL)
    return grid


class TestGridProperties:
    def test_dimensions(self, g: Grid) -> None:
        assert g.rows == 4
        assert g.cols == 4

    def test_num_states(self, g: Grid) -> None:
        assert g.num_states == 16

    def test_num_actions(self, g: Grid) -> None:
        assert g.num_actions == 4


class TestGridCellManagement:
    def test_get_set_cell(self, g: Grid) -> None:
        g.set_cell(1, 1, CellType.BUILDING)
        assert g.get_cell(1, 1) is CellType.BUILDING

    def test_set_start_clears_previous(self, g: Grid) -> None:
        g.set_cell(1, 0, CellType.START)
        assert g.get_cell(0, 0) is CellType.EMPTY  # old start cleared
        assert g.get_cell(1, 0) is CellType.START

    def test_cycle_cell(self, g: Grid) -> None:
        g.set_cell(2, 2, CellType.EMPTY)
        g.cycle_cell(2, 2)
        assert g.get_cell(2, 2) is CellType.BUILDING


class TestGridReset:
    def test_reset_returns_start(self, g: Grid) -> None:
        state = g.reset()
        assert state.row == 0
        assert state.col == 0
        assert state.done is False
        assert state.total_reward == 0.0


class TestGridStep:
    def test_step_down_moves_drone(self, g: Grid) -> None:
        g.reset()
        g.step(ACTION_DOWN)
        assert g.state.row == 1
        assert g.state.col == 0

    def test_step_right_moves_drone(self, g: Grid) -> None:
        g.reset()
        g.step(ACTION_RIGHT)
        assert g.state.row == 0
        assert g.state.col == 1

    def test_wall_hit_penalty(self, g: Grid) -> None:
        g.reset()
        # At (0,0), going UP hits the wall
        _, reward, _ = g.step(ACTION_UP)
        assert reward == REWARDS["wall_hit"]
        assert g.state.row == 0  # didn't move

    def test_building_block(self, g: Grid) -> None:
        g.set_cell(1, 0, CellType.BUILDING)
        g.reset()
        _, reward, _ = g.step(ACTION_DOWN)
        assert g.state.row == 0  # blocked

    def test_goal_terminates(self, g: Grid) -> None:
        g.reset()
        # Walk to (3,3): right×3, down×3
        for _ in range(3):
            g.step(ACTION_RIGHT)
        for _ in range(3):
            g.step(ACTION_DOWN)
        assert g.state.done is True

    def test_trap_terminates(self, g: Grid) -> None:
        g.set_cell(0, 1, CellType.TRAP)
        g.reset()
        _, reward, done = g.step(ACTION_RIGHT)
        assert done is True
        assert reward == REWARDS["trap"]

    def test_wind_applies_penalty(self, g: Grid) -> None:
        g.set_cell(0, 1, CellType.WIND)
        g.reset()
        _, reward, _ = g.step(ACTION_RIGHT)
        assert reward == REWARDS["wind"]

    def test_step_increments_counter(self, g: Grid) -> None:
        g.reset()
        g.step(ACTION_RIGHT)
        assert g.state.steps == 1

    def test_max_steps_truncation(self) -> None:
        grid = Grid(4, 4, REWARDS, max_steps=2)
        grid.set_cell(0, 0, CellType.START)
        grid.reset()
        grid.step(ACTION_RIGHT)
        _, _, done = grid.step(ACTION_RIGHT)
        assert done is True
        assert grid.state.truncated is True
