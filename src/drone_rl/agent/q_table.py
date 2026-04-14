"""QTable — numpy array backed Q-value store with Bellman update."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np


class QTable:
    """Store Q(s, a) values and apply the Bellman update rule."""

    def __init__(self, num_states: int, num_actions: int) -> None:
        """Initialise all Q-values to zero."""
        self._num_states = num_states
        self._num_actions = num_actions
        self._table: np.ndarray = np.zeros(
            (num_states, num_actions), dtype=np.float64
        )

    # ── Properties ────────────────────────────────────────────────────────────

    @property
    def table(self) -> np.ndarray:
        """Underlying numpy array (shape: num_states × num_actions)."""
        return self._table

    @property
    def num_states(self) -> int:
        """Number of states in the table."""
        return self._num_states

    @property
    def num_actions(self) -> int:
        """Number of actions per state."""
        return self._num_actions

    # ── Core operations ───────────────────────────────────────────────────────

    def get(self, state: int, action: int) -> float:
        """Return Q(state, action)."""
        return float(self._table[state, action])

    def best_action(self, state: int) -> int:
        """Return argmax_a Q(state, a)."""
        return int(np.argmax(self._table[state]))

    def update(
        self,
        state: int,
        action: int,
        reward: float,
        next_state: int,
        alpha: float,
        gamma: float,
        terminal: bool = False,
    ) -> float:
        """Apply Bellman update; return |delta| (absolute Q-value change)."""
        future = 0.0 if terminal else float(np.max(self._table[next_state]))
        target = reward + gamma * future
        delta = target - self._table[state, action]
        self._table[state, action] += alpha * delta
        return abs(float(alpha * delta))

    def reset(self) -> None:
        """Zero-out the entire Q-Table."""
        self._table[:] = 0.0

    # ── Serialisation ─────────────────────────────────────────────────────────

    def save(self, path: str | Path) -> Path:
        """Persist Q-Table to a JSON file; return the resolved path."""
        out = Path(path)
        out.parent.mkdir(parents=True, exist_ok=True)
        payload = {
            "num_states": self._num_states,
            "num_actions": self._num_actions,
            "table": self._table.tolist(),
        }
        with out.open("w", encoding="utf-8") as fh:
            json.dump(payload, fh)
        return out

    @classmethod
    def load(cls, path: str | Path) -> QTable:
        """Load a Q-Table from a JSON file and return a new QTable instance."""
        with Path(path).open(encoding="utf-8") as fh:
            payload = json.load(fh)
        qt = cls(payload["num_states"], payload["num_actions"])
        qt._table = np.array(payload["table"], dtype=np.float64)
        return qt
