"""Unit tests for StatsCollector."""

from pathlib import Path

import pytest

from drone_rl.shared.stats_collector import StatsCollector


@pytest.fixture
def sc() -> StatsCollector:
    s = StatsCollector()
    s.record(1, -50.0, 20, 0.9)
    s.record(2, -30.0, 15, 0.81)
    s.record(3, 5.0, 8, 0.73)
    return s


class TestStatsCollectorRecord:
    def test_episode_count(self, sc: StatsCollector) -> None:
        assert sc.episode_count == 3

    def test_rewards_list(self, sc: StatsCollector) -> None:
        assert sc.rewards == [-50.0, -30.0, 5.0]

    def test_steps_list(self, sc: StatsCollector) -> None:
        assert sc.steps == [20, 15, 8]

    def test_epsilons_list(self, sc: StatsCollector) -> None:
        assert sc.epsilons[0] == pytest.approx(0.9)

    def test_latest_returns_last(self, sc: StatsCollector) -> None:
        latest = sc.latest()
        assert latest is not None
        assert latest.episode == 3
        assert latest.total_reward == 5.0


class TestStatsCollectorEmpty:
    def test_latest_returns_none_when_empty(self) -> None:
        s = StatsCollector()
        assert s.latest() is None

    def test_episode_count_zero(self) -> None:
        assert StatsCollector().episode_count == 0


class TestStatsCollectorReset:
    def test_reset_clears_records(self, sc: StatsCollector) -> None:
        sc.reset()
        assert sc.episode_count == 0
        assert sc.rewards == []


class TestStatsCollectorCSV:
    def test_save_csv(self, sc: StatsCollector, tmp_path: Path) -> None:
        path = tmp_path / "stats.csv"
        result = sc.save_csv(path)
        assert result.exists()
        lines = result.read_text().splitlines()
        assert lines[0] == "episode,total_reward,steps,epsilon"
        assert len(lines) == 4  # header + 3 records

    def test_save_csv_creates_dirs(self, sc: StatsCollector, tmp_path: Path) -> None:
        path = tmp_path / "sub" / "dir" / "stats.csv"
        sc.save_csv(path)
        assert path.exists()
