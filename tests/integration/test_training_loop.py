"""Integration test: full training loop through SDK."""

import time
from pathlib import Path

import pytest

from drone_rl.environment.cell import CellType
from drone_rl.sdk.sdk import DroneRLSDK
from drone_rl.shared.config import ConfigManager


@pytest.fixture
def sdk(config: ConfigManager) -> DroneRLSDK:
    """SDK wired to the temp config, with start/goal pre-set."""
    s = DroneRLSDK(config)
    s.grid.set_cell(0, 0, CellType.START)
    s.grid.set_cell(3, 3, CellType.GOAL)
    return s


class TestTrainingLoop:
    def test_training_records_stats(self, sdk: DroneRLSDK) -> None:
        sdk.run_training(episodes=30)
        deadline = time.time() + 10.0
        while sdk.is_training and time.time() < deadline:
            time.sleep(0.05)
        assert not sdk.is_training
        assert sdk.stats.episode_count > 0

    def test_epsilon_decays_during_training(self, sdk: DroneRLSDK) -> None:
        initial_eps = sdk.agent.epsilon
        sdk.run_training(episodes=20)
        deadline = time.time() + 10.0
        while sdk.is_training and time.time() < deadline:
            time.sleep(0.05)
        assert sdk.agent.epsilon < initial_eps

    def test_q_table_nonzero_after_training(self, sdk: DroneRLSDK) -> None:
        sdk.run_training(episodes=50)
        deadline = time.time() + 15.0
        while sdk.is_training and time.time() < deadline:
            time.sleep(0.05)
        assert sdk.agent.q_table.table.sum() != 0.0

    def test_optimal_path_found(self, sdk: DroneRLSDK) -> None:
        sdk.run_training(episodes=100)
        deadline = time.time() + 15.0
        while sdk.is_training and time.time() < deadline:
            time.sleep(0.05)
        path = sdk.get_optimal_path()
        assert len(path) >= 2
        assert path[0] == (0, 0)

    def test_save_load_q_table(self, sdk: DroneRLSDK, tmp_path: Path) -> None:
        sdk.run_training(episodes=20)
        deadline = time.time() + 10.0
        while sdk.is_training and time.time() < deadline:
            time.sleep(0.05)
        import numpy as np
        original = sdk.agent.q_table.table.copy()
        save_path = tmp_path / "q_table.json"
        sdk.save_q_table(save_path)
        sdk.reset()
        sdk.load_q_table(save_path)
        assert np.allclose(original, sdk.agent.q_table.table)

    def test_reset_clears_stats(self, sdk: DroneRLSDK) -> None:
        sdk.run_training(episodes=10)
        deadline = time.time() + 10.0
        while sdk.is_training and time.time() < deadline:
            time.sleep(0.05)
        sdk.reset()
        assert sdk.stats.episode_count == 0

    def test_stop_training(self, sdk: DroneRLSDK) -> None:
        sdk.run_training(episodes=100_000)
        time.sleep(0.1)
        sdk.stop_training()
        deadline = time.time() + 5.0
        while sdk.is_training and time.time() < deadline:
            time.sleep(0.05)
        assert not sdk.is_training
