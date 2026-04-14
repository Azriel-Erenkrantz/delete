"""ConfigManager — loads and validates config/setup.json."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


class ConfigManager:
    """Load and provide typed access to setup.json configuration."""

    _REQUIRED_SECTIONS = ("grid", "rewards", "agent", "training", "gui")

    def __init__(self, config_path: str | Path = "config/setup.json") -> None:
        """Load config from *config_path*."""
        self._path = Path(config_path)
        self._data: dict[str, Any] = self._load()

    # ── Public interface ──────────────────────────────────────────────────────

    @property
    def grid(self) -> dict[str, Any]:
        """Grid dimensions and cell pixel size."""
        return self._data["grid"]

    @property
    def rewards(self) -> dict[str, float]:
        """Reward values keyed by event type."""
        return self._data["rewards"]

    @property
    def agent(self) -> dict[str, Any]:
        """RL hyperparameters (alpha, gamma, epsilon, …)."""
        return self._data["agent"]

    @property
    def training(self) -> dict[str, Any]:
        """Training loop settings (episodes, convergence, …)."""
        return self._data["training"]

    @property
    def gui(self) -> dict[str, Any]:
        """GUI settings (window title, FPS, …)."""
        return self._data["gui"]

    def get(self, section: str, key: str, default: Any = None) -> Any:
        """Return ``data[section][key]`` or *default* if absent."""
        return self._data.get(section, {}).get(key, default)

    # ── Internal ──────────────────────────────────────────────────────────────

    def _load(self) -> dict[str, Any]:
        if not self._path.exists():
            raise FileNotFoundError(f"Config not found: {self._path}")
        with self._path.open(encoding="utf-8") as fh:
            data = json.load(fh)
        self._validate(data)
        return data

    def _validate(self, data: dict[str, Any]) -> None:
        for section in self._REQUIRED_SECTIONS:
            if section not in data:
                raise ValueError(f"Config missing required section: '{section}'")
