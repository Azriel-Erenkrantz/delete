"""Unit tests for ConfigManager."""

import json
from pathlib import Path

import pytest

from drone_rl.shared.config import ConfigManager


def _write_cfg(tmp_path: Path, data: dict) -> Path:
    p = tmp_path / "setup.json"
    p.write_text(json.dumps(data))
    return p


_FULL = {
    "version": "1.00",
    "grid": {"rows": 10, "cols": 10, "cell_size_px": 60},
    "rewards": {"step": -1, "goal": 10, "trap": -100, "wall_hit": -1, "wind": -2},
    "agent": {"alpha": 0.1, "gamma": 0.9, "epsilon_start": 1.0,
               "epsilon_min": 0.01, "epsilon_decay": 0.995,
               "max_steps_per_episode": 200},
    "training": {"default_episodes": 3000, "convergence_threshold": 0.01,
                  "convergence_window": 20, "save_results": True, "results_dir": "results/"},
    "gui": {"window_title": "Test", "stats_panel_width": 320,
             "fps": 30, "training_render_every_n": 10},
}


class TestConfigLoad:
    def test_loads_successfully(self, tmp_path: Path) -> None:
        cfg = ConfigManager(_write_cfg(tmp_path, _FULL))
        assert cfg.grid["rows"] == 10

    def test_missing_file_raises(self, tmp_path: Path) -> None:
        with pytest.raises(FileNotFoundError):
            ConfigManager(tmp_path / "nonexistent.json")

    def test_missing_section_raises(self, tmp_path: Path) -> None:
        bad = {k: v for k, v in _FULL.items() if k != "agent"}
        with pytest.raises(ValueError, match="agent"):
            ConfigManager(_write_cfg(tmp_path, bad))


class TestConfigSections:
    def test_grid_section(self, tmp_path: Path) -> None:
        cfg = ConfigManager(_write_cfg(tmp_path, _FULL))
        assert cfg.grid["cols"] == 10

    def test_rewards_section(self, tmp_path: Path) -> None:
        cfg = ConfigManager(_write_cfg(tmp_path, _FULL))
        assert cfg.rewards["goal"] == 10

    def test_agent_section(self, tmp_path: Path) -> None:
        cfg = ConfigManager(_write_cfg(tmp_path, _FULL))
        assert cfg.agent["alpha"] == 0.1

    def test_training_section(self, tmp_path: Path) -> None:
        cfg = ConfigManager(_write_cfg(tmp_path, _FULL))
        assert cfg.training["default_episodes"] == 3000

    def test_gui_section(self, tmp_path: Path) -> None:
        cfg = ConfigManager(_write_cfg(tmp_path, _FULL))
        assert cfg.gui["fps"] == 30


class TestConfigGet:
    def test_get_existing_key(self, tmp_path: Path) -> None:
        cfg = ConfigManager(_write_cfg(tmp_path, _FULL))
        assert cfg.get("grid", "rows") == 10

    def test_get_missing_key_default(self, tmp_path: Path) -> None:
        cfg = ConfigManager(_write_cfg(tmp_path, _FULL))
        assert cfg.get("grid", "nonexistent", 99) == 99

    def test_get_missing_section_default(self, tmp_path: Path) -> None:
        cfg = ConfigManager(_write_cfg(tmp_path, _FULL))
        assert cfg.get("nope", "key", "fallback") == "fallback"
