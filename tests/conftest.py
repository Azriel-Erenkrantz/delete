"""Shared pytest fixtures for all test modules."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from drone_rl.agent.q_agent import QLearningAgent
from drone_rl.agent.q_table import QTable
from drone_rl.environment.cell import CellType
from drone_rl.environment.grid import Grid
from drone_rl.shared.config import ConfigManager
from drone_rl.shared.stats_collector import StatsCollector

REWARDS = {
    "step": -1.0,
    "goal": 10.0,
    "trap": -100.0,
    "wall_hit": -1.0,
    "wind": -2.0,
}


@pytest.fixture
def small_grid() -> Grid:
    """4×4 grid with default rewards, no obstacles."""
    return Grid(rows=4, cols=4, rewards=REWARDS, max_steps=50)


@pytest.fixture
def simple_grid() -> Grid:
    """4×4 grid pre-configured with START at (0,0) and GOAL at (3,3)."""
    g = Grid(rows=4, cols=4, rewards=REWARDS, max_steps=50)
    g.set_cell(0, 0, CellType.START)
    g.set_cell(3, 3, CellType.GOAL)
    return g


@pytest.fixture
def qtable() -> QTable:
    """16-state, 4-action Q-Table (for 4×4 grid)."""
    return QTable(num_states=16, num_actions=4)


@pytest.fixture
def agent() -> QLearningAgent:
    """Standard agent for 16-state environment."""
    return QLearningAgent(
        num_states=16,
        alpha=0.1,
        gamma=0.9,
        epsilon=1.0,
        epsilon_min=0.01,
        epsilon_decay=0.99,
    )


@pytest.fixture
def stats() -> StatsCollector:
    """Fresh StatsCollector."""
    return StatsCollector()


@pytest.fixture
def config_file(tmp_path: Path) -> Path:
    """Write a minimal setup.json to a temp directory."""
    data = {
        "version": "1.00",
        "grid": {"rows": 4, "cols": 4, "cell_size_px": 60},
        "rewards": REWARDS,
        "agent": {
            "alpha": 0.1, "gamma": 0.9,
            "epsilon_start": 1.0, "epsilon_min": 0.01,
            "epsilon_decay": 0.99, "max_steps_per_episode": 50,
        },
        "training": {
            "default_episodes": 100, "convergence_threshold": 0.01,
            "convergence_window": 5, "save_results": False, "results_dir": "results/",
        },
        "gui": {
            "window_title": "Test", "stats_panel_width": 300,
            "fps": 30, "training_render_every_n": 10,
            "default_step_delay_ms": 0,
        },
    }
    p = tmp_path / "setup.json"
    p.write_text(json.dumps(data))
    return p


@pytest.fixture
def config(config_file: Path) -> ConfigManager:
    """ConfigManager loaded from the temp setup.json."""
    return ConfigManager(config_file)
