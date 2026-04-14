"""Trainer — episode loop, convergence detection, threaded execution."""

from __future__ import annotations

import threading
from collections import deque
from collections.abc import Callable

from drone_rl.agent.q_agent import QLearningAgent
from drone_rl.environment.grid import Grid
from drone_rl.shared.stats_collector import StatsCollector


class Trainer:
    """Orchestrate Q-Learning training across multiple episodes."""

    def __init__(
        self,
        grid: Grid,
        agent: QLearningAgent,
        stats: StatsCollector,
        episodes: int = 3000,
        convergence_threshold: float = 0.01,
        convergence_window: int = 20,
        on_episode_end: Callable[[int], None] | None = None,
        step_delay_s: float = 0.0,
    ) -> None:
        """Wire up dependencies; do not start training yet."""
        self._grid = grid
        self._agent = agent
        self._stats = stats
        self._episodes = episodes
        self._threshold = convergence_threshold
        self._window = convergence_window
        self._on_episode_end = on_episode_end
        self._stop_event = threading.Event()
        self._thread: threading.Thread | None = None
        self._lock = threading.Lock()
        self.converged = False
        self.running = False
        self.step_delay_s = step_delay_s  # mutable: live speed control

    # ── Public API ────────────────────────────────────────────────────────────

    def start(self) -> None:
        """Launch training in a background thread."""
        self._stop_event.clear()
        self.converged = False
        self.running = True
        self._thread = threading.Thread(target=self._run, daemon=True)
        self._thread.start()

    def stop(self) -> None:
        """Signal the training thread to halt after the current episode."""
        self._stop_event.set()

    def join(self, timeout: float | None = None) -> None:
        """Wait for the training thread to finish."""
        if self._thread:
            self._thread.join(timeout)

    @property
    def is_alive(self) -> bool:
        """True while the training thread is still running."""
        return self._thread is not None and self._thread.is_alive()

    # ── Episode loop ──────────────────────────────────────────────────────────

    def _run(self) -> None:
        """Main training loop — runs in a background thread."""
        delta_window: deque[float] = deque(maxlen=self._window)
        try:
            for ep in range(1, self._episodes + 1):
                if self._stop_event.is_set():
                    break
                max_delta = self._run_episode()
                delta_window.append(max_delta)

                ep_state = self._grid.state
                with self._lock:
                    self._stats.record(
                        ep,
                        ep_state.total_reward,
                        ep_state.steps,
                        self._agent.epsilon,
                    )
                self._agent.decay_epsilon()

                if self._on_episode_end:
                    self._on_episode_end(ep)

                if (
                    len(delta_window) == self._window
                    and max(delta_window) < self._threshold
                ):
                    self.converged = True
                    break
        finally:
            self.running = False

    def _run_episode(self) -> float:
        """Run a single episode; return the max Q-value delta observed."""
        state = self._grid.reset()
        max_delta = 0.0

        while not state.done:
            flat = state.to_flat_index(self._grid.cols)
            action = self._agent.choose_action(flat)
            next_flat, reward, done = self._grid.step(action)
            delta = self._agent.learn(flat, action, reward, next_flat, done)
            max_delta = max(max_delta, delta)
            state = self._grid.state

            if self.step_delay_s > 0 and self._stop_event.wait(self.step_delay_s):
                break

        return max_delta
