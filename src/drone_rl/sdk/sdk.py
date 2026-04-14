"""DroneRLSDK — facade exposing all operations to the GUI layer."""

from __future__ import annotations

from collections.abc import Callable
from pathlib import Path

from drone_rl.agent.q_agent import QLearningAgent
from drone_rl.environment.cell import CellType
from drone_rl.environment.grid import Grid
from drone_rl.shared.config import ConfigManager
from drone_rl.shared.stats_collector import StatsCollector
from drone_rl.training.trainer import Trainer


class DroneRLSDK:
    """Single entry point for environment, agent, training, and persistence."""

    def __init__(self, config: ConfigManager) -> None:
        """Build all components from *config*."""
        self._cfg = config
        self._stats = StatsCollector()
        self._grid = self._build_grid()
        self._agent = self._build_agent()
        self._trainer: Trainer | None = None

    # ── Training ──────────────────────────────────────────────────────────────

    def run_training(
        self,
        episodes: int | None = None,
        on_episode_end: Callable[[int], None] | None = None,
    ) -> None:
        """Start training in a background thread."""
        n = episodes or self._cfg.training.get("default_episodes", 3000)
        self._trainer = Trainer(
            grid=self._grid,
            agent=self._agent,
            stats=self._stats,
            episodes=n,
            convergence_threshold=self._cfg.training.get(
                "convergence_threshold", 0.01
            ),
            convergence_window=self._cfg.training.get("convergence_window", 20),
            on_episode_end=on_episode_end,
        )
        self._trainer.start()

    def stop_training(self) -> None:
        """Signal the training thread to stop after the current episode."""
        if self._trainer:
            self._trainer.stop()

    @property
    def is_training(self) -> bool:
        """True while training is in progress."""
        return bool(self._trainer and self._trainer.is_alive)

    @property
    def converged(self) -> bool:
        """True if training ended due to convergence."""
        return bool(self._trainer and self._trainer.converged)

    # ── Path ──────────────────────────────────────────────────────────────────

    def get_optimal_path(self) -> list[tuple[int, int]]:
        """Run greedy policy and return (row, col) path list."""
        max_steps = self._cfg.agent.get("max_steps_per_episode", 200)
        return self._agent.get_optimal_path(self._grid, max_steps)

    # ── Grid editing ──────────────────────────────────────────────────────────

    def cycle_cell(self, row: int, col: int) -> None:
        """Cycle the cell type at *(row, col)* for the GUI editor."""
        self._grid.cycle_cell(row, col)

    def get_cell(self, row: int, col: int) -> CellType:
        """Return the CellType at *(row, col)*."""
        return self._grid.get_cell(row, col)

    # ── Persistence ───────────────────────────────────────────────────────────

    def save_q_table(self, path: str | Path = "results/q_table.json") -> Path:
        """Save the current Q-Table to *path*."""
        self._agent.save_q_table(str(path))
        return Path(path)

    def load_q_table(self, path: str | Path) -> None:
        """Load a Q-Table from *path* into the agent."""
        self._agent.load_q_table(str(path))

    def save_results(self) -> None:
        """Export training CSV to results/ if save_results is enabled."""
        if self._cfg.training.get("save_results", True):
            results_dir = Path(self._cfg.training.get("results_dir", "results/"))
            self._stats.save_csv(results_dir / "training_stats.csv")

    # ── Reset ─────────────────────────────────────────────────────────────────

    def reset(self) -> None:
        """Reset agent and stats; keep the current grid layout."""
        self._agent.reset()
        self._stats.reset()
        self._trainer = None

    # ── Accessors ─────────────────────────────────────────────────────────────

    @property
    def grid(self) -> Grid:
        """Direct access to the Grid (read-only semantics for GUI)."""
        return self._grid

    @property
    def stats(self) -> StatsCollector:
        """Training statistics collector."""
        return self._stats

    @property
    def agent(self) -> QLearningAgent:
        """The Q-Learning agent."""
        return self._agent

    # ── Builders ──────────────────────────────────────────────────────────────

    def _build_grid(self) -> Grid:
        g = self._cfg.grid
        return Grid(
            rows=g["rows"],
            cols=g["cols"],
            rewards=self._cfg.rewards,
            max_steps=self._cfg.agent.get("max_steps_per_episode", 200),
        )

    def _build_agent(self) -> QLearningAgent:
        a = self._cfg.agent
        return QLearningAgent(
            num_states=self._grid.num_states,
            alpha=a["alpha"],
            gamma=a["gamma"],
            epsilon=a["epsilon_start"],
            epsilon_min=a["epsilon_min"],
            epsilon_decay=a["epsilon_decay"],
        )
