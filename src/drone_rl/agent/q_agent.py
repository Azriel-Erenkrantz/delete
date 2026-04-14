"""QLearningAgent — ε-greedy policy and episode orchestration."""

from __future__ import annotations

import random
from typing import TYPE_CHECKING

from drone_rl.agent.q_table import QTable
from drone_rl.constants import NUM_ACTIONS

if TYPE_CHECKING:
    from drone_rl.environment.grid import Grid


class QLearningAgent:
    """Tabular Q-Learning agent with ε-greedy exploration."""

    def __init__(
        self,
        num_states: int,
        alpha: float = 0.1,
        gamma: float = 0.9,
        epsilon: float = 1.0,
        epsilon_min: float = 0.01,
        epsilon_decay: float = 0.995,
    ) -> None:
        """Initialise agent with hyperparameters."""
        self.alpha = alpha
        self.gamma = gamma
        self.epsilon = epsilon
        self.epsilon_min = epsilon_min
        self.epsilon_decay = epsilon_decay
        self.q_table = QTable(num_states, NUM_ACTIONS)
        self._rng = random.Random()

    # ── Policy ────────────────────────────────────────────────────────────────

    def choose_action(self, state: int) -> int:
        """Select action via ε-greedy; *state* is the flat state index."""
        if self._rng.random() < self.epsilon:
            return self._rng.randrange(NUM_ACTIONS)
        return self.q_table.best_action(state)

    def greedy_action(self, state: int) -> int:
        """Always exploit: return argmax Q(state, ·)."""
        return self.q_table.best_action(state)

    # ── Learning step ─────────────────────────────────────────────────────────

    def learn(
        self,
        state: int,
        action: int,
        reward: float,
        next_state: int,
        terminal: bool,
    ) -> float:
        """Apply Bellman update and return |delta|."""
        return self.q_table.update(
            state, action, reward, next_state,
            self.alpha, self.gamma, terminal,
        )

    # ── Epsilon decay ─────────────────────────────────────────────────────────

    def decay_epsilon(self) -> None:
        """Decay ε by one step (call once per episode end)."""
        self.epsilon = max(self.epsilon_min, self.epsilon * self.epsilon_decay)

    # ── Greedy path extraction ────────────────────────────────────────────────

    def get_optimal_path(
        self, grid: Grid, max_steps: int = 500
    ) -> list[tuple[int, int]]:
        """Run greedy policy from start; return list of (row, col) positions."""
        state = grid.reset()
        path = [state.position]
        for _ in range(max_steps):
            if state.done:
                break
            flat = state.to_flat_index(grid.cols)
            action = self.greedy_action(flat)
            _, _, done = grid.step(action)
            path.append(grid.state.position)
            if done:
                break
        return path

    # ── Serialisation pass-through ────────────────────────────────────────────

    def save_q_table(self, path: str) -> None:
        """Delegate Q-Table save to QTable instance."""
        self.q_table.save(path)

    def load_q_table(self, path: str) -> None:
        """Replace current Q-Table with one loaded from *path*."""
        loaded = QTable.load(path)
        self.q_table = loaded

    def reset(self) -> None:
        """Zero Q-Table and restore epsilon to starting value 1.0."""
        self.q_table.reset()
        self.epsilon = 1.0
