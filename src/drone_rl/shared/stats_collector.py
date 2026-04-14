"""StatsCollector — records and exports training metrics."""

from __future__ import annotations

import csv
from pathlib import Path
from typing import NamedTuple


class EpisodeStats(NamedTuple):
    """Metrics captured at the end of one training episode."""

    episode: int
    total_reward: float
    steps: int
    epsilon: float


class StatsCollector:
    """Accumulate per-episode stats and export to CSV / summary dict."""

    def __init__(self) -> None:
        """Initialise with empty history."""
        self._records: list[EpisodeStats] = []

    # ── Recording ─────────────────────────────────────────────────────────────

    def record(
        self,
        episode: int,
        total_reward: float,
        steps: int,
        epsilon: float,
    ) -> None:
        """Append one episode's stats."""
        self._records.append(EpisodeStats(episode, total_reward, steps, epsilon))

    def reset(self) -> None:
        """Clear all recorded data."""
        self._records.clear()

    # ── Access ────────────────────────────────────────────────────────────────

    @property
    def rewards(self) -> list[float]:
        """Total reward per episode (ordered)."""
        return [r.total_reward for r in self._records]

    @property
    def steps(self) -> list[int]:
        """Step count per episode (ordered)."""
        return [r.steps for r in self._records]

    @property
    def epsilons(self) -> list[float]:
        """Epsilon value per episode (ordered)."""
        return [r.epsilon for r in self._records]

    @property
    def episode_count(self) -> int:
        """Number of episodes recorded so far."""
        return len(self._records)

    def latest(self) -> EpisodeStats | None:
        """Return the most recent episode stats, or None if empty."""
        return self._records[-1] if self._records else None

    # ── Export ────────────────────────────────────────────────────────────────

    def save_csv(self, path: str | Path) -> Path:
        """Write all records to a CSV file; return the resolved path."""
        out = Path(path)
        out.parent.mkdir(parents=True, exist_ok=True)
        with out.open("w", newline="", encoding="utf-8") as fh:
            writer = csv.writer(fh)
            writer.writerow(["episode", "total_reward", "steps", "epsilon"])
            writer.writerows(self._records)
        return out
