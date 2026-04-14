"""Unit tests for QTable."""

from pathlib import Path

import numpy as np
import pytest

from drone_rl.agent.q_table import QTable


@pytest.fixture
def qt() -> QTable:
    return QTable(num_states=4, num_actions=4)


class TestQTableInit:
    def test_shape(self, qt: QTable) -> None:
        assert qt.table.shape == (4, 4)

    def test_zeros(self, qt: QTable) -> None:
        assert np.all(qt.table == 0.0)

    def test_properties(self, qt: QTable) -> None:
        assert qt.num_states == 4
        assert qt.num_actions == 4


class TestQTableGet:
    def test_initial_value(self, qt: QTable) -> None:
        assert qt.get(0, 0) == 0.0

    def test_best_action_zeros(self, qt: QTable) -> None:
        # All zeros → argmax returns 0 (first index)
        assert qt.best_action(0) == 0


class TestQTableUpdate:
    def test_bellman_update_non_terminal(self, qt: QTable) -> None:
        # Q(0,1) += 0.1 * (5 + 0.9 * max Q(1,·) - Q(0,1))
        # = 0.1 * (5 + 0) = 0.5
        delta = qt.update(0, 1, 5.0, 1, alpha=0.1, gamma=0.9, terminal=False)
        assert abs(qt.get(0, 1) - 0.5) < 1e-9
        assert abs(delta - 0.5) < 1e-9

    def test_bellman_update_terminal(self, qt: QTable) -> None:
        qt.update(0, 2, -100.0, 1, alpha=0.1, gamma=0.9, terminal=True)
        assert abs(qt.get(0, 2) - (-10.0)) < 1e-9

    def test_returns_abs_delta(self, qt: QTable) -> None:
        delta = qt.update(0, 0, -1.0, 0, alpha=0.5, gamma=0.9, terminal=True)
        assert delta >= 0.0

    def test_best_action_after_update(self, qt: QTable) -> None:
        qt.update(2, 3, 10.0, 0, alpha=1.0, gamma=0.9, terminal=True)
        assert qt.best_action(2) == 3


class TestQTableReset:
    def test_reset_zeros(self, qt: QTable) -> None:
        qt.update(0, 0, 5.0, 1, alpha=1.0, gamma=0.9)
        qt.reset()
        assert np.all(qt.table == 0.0)


class TestQTableSerialization:
    def test_save_load_roundtrip(self, tmp_path: Path, qt: QTable) -> None:
        qt.update(1, 2, 7.0, 3, alpha=1.0, gamma=0.9)
        path = tmp_path / "q.json"
        qt.save(path)
        loaded = QTable.load(path)
        assert np.allclose(qt.table, loaded.table)
        assert loaded.num_states == qt.num_states
        assert loaded.num_actions == qt.num_actions

    def test_save_creates_file(self, tmp_path: Path, qt: QTable) -> None:
        path = tmp_path / "sub" / "q.json"
        qt.save(path)
        assert path.exists()
