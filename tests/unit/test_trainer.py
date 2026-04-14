"""Unit tests for the Trainer class."""

import time

from drone_rl.agent.q_agent import QLearningAgent
from drone_rl.environment.cell import CellType
from drone_rl.environment.grid import Grid
from drone_rl.shared.stats_collector import StatsCollector
from drone_rl.training.trainer import Trainer

REWARDS = {
    "step": -1.0, "goal": 10.0, "trap": -100.0, "wall_hit": -1.0, "wind": -2.0
}


def _make_trainer(episodes: int = 50) -> tuple[Trainer, Grid, QLearningAgent]:
    g = Grid(4, 4, REWARDS, max_steps=20)
    g.set_cell(0, 0, CellType.START)
    g.set_cell(3, 3, CellType.GOAL)
    ag = QLearningAgent(16, alpha=0.1, gamma=0.9, epsilon=1.0,
                        epsilon_min=0.01, epsilon_decay=0.99)
    stats = StatsCollector()
    t = Trainer(g, ag, stats, episodes=episodes,
                convergence_threshold=0.001, convergence_window=5)
    return t, g, ag


class TestTrainerLifecycle:
    def test_start_and_join(self) -> None:
        t, _, _ = _make_trainer(20)
        t.start()
        t.join(timeout=10.0)
        assert not t.is_alive

    def test_running_flag(self) -> None:
        t, _, _ = _make_trainer(200)
        t.start()
        assert t.running is True
        t.stop()
        t.join(timeout=5.0)
        assert t.running is False

    def test_stop_before_finish(self) -> None:
        t, _, _ = _make_trainer(10_000)
        t.start()
        time.sleep(0.05)
        t.stop()
        t.join(timeout=5.0)
        assert not t.is_alive


class TestTrainerStats:
    def test_records_stats_after_run(self) -> None:
        g = Grid(4, 4, REWARDS, max_steps=20)
        g.set_cell(0, 0, CellType.START)
        g.set_cell(3, 3, CellType.GOAL)
        ag = QLearningAgent(16, alpha=0.1, gamma=0.9, epsilon=1.0,
                            epsilon_min=0.01, epsilon_decay=0.99)
        stats = StatsCollector()
        t = Trainer(g, ag, stats, episodes=10,
                    convergence_threshold=0.0001, convergence_window=3)
        t.start()
        t.join(timeout=10.0)
        assert stats.episode_count >= 1

    def test_callback_called(self) -> None:
        calls: list[int] = []
        t, _, _ = _make_trainer(5)
        t._on_episode_end = calls.append
        t.start()
        t.join(timeout=10.0)
        assert len(calls) >= 1
