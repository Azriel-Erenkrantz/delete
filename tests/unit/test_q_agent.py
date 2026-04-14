"""Unit tests for QLearningAgent."""

import pytest

from drone_rl.agent.q_agent import QLearningAgent
from drone_rl.constants import NUM_ACTIONS
from drone_rl.environment.cell import CellType
from drone_rl.environment.grid import Grid

REWARDS = {
    "step": -1.0, "goal": 10.0, "trap": -100.0, "wall_hit": -1.0, "wind": -2.0
}


@pytest.fixture
def ag() -> QLearningAgent:
    return QLearningAgent(
        num_states=16,
        alpha=0.1,
        gamma=0.9,
        epsilon=1.0,
        epsilon_min=0.01,
        epsilon_decay=0.9,
    )


class TestQLearningAgentInit:
    def test_epsilon_starts_at_one(self, ag: QLearningAgent) -> None:
        assert ag.epsilon == 1.0

    def test_q_table_zeros(self, ag: QLearningAgent) -> None:
        assert ag.q_table.table.sum() == 0.0


class TestChooseAction:
    def test_always_explores_at_epsilon_one(self, ag: QLearningAgent) -> None:
        ag.epsilon = 1.0
        actions = {ag.choose_action(0) for _ in range(100)}
        assert len(actions) > 1  # random exploration produces varied actions

    def test_always_exploits_at_epsilon_zero(self, ag: QLearningAgent) -> None:
        ag.epsilon = 0.0
        # All Q-values are zero → best_action is always 0
        actions = {ag.choose_action(5) for _ in range(20)}
        assert actions == {0}

    def test_action_in_valid_range(self, ag: QLearningAgent) -> None:
        for _ in range(50):
            assert 0 <= ag.choose_action(0) < NUM_ACTIONS


class TestGreedyAction:
    def test_greedy_returns_best(self, ag: QLearningAgent) -> None:
        ag.q_table.update(3, 2, 5.0, 0, alpha=1.0, gamma=0.9, terminal=True)
        assert ag.greedy_action(3) == 2


class TestLearn:
    def test_learn_updates_q_table(self, ag: QLearningAgent) -> None:
        delta = ag.learn(0, 1, -1.0, 1, terminal=False)
        assert delta >= 0.0
        assert ag.q_table.get(0, 1) != 0.0


class TestEpsilonDecay:
    def test_decay_reduces_epsilon(self, ag: QLearningAgent) -> None:
        initial = ag.epsilon
        ag.decay_epsilon()
        assert ag.epsilon < initial

    def test_decay_respects_minimum(self, ag: QLearningAgent) -> None:
        ag.epsilon = ag.epsilon_min
        ag.decay_epsilon()
        assert ag.epsilon == ag.epsilon_min


class TestReset:
    def test_reset_zeroes_q_table(self, ag: QLearningAgent) -> None:
        ag.learn(0, 0, 5.0, 1, terminal=False)
        ag.reset()
        assert ag.q_table.table.sum() == 0.0

    def test_reset_restores_epsilon(self, ag: QLearningAgent) -> None:
        ag.epsilon = 0.05
        ag.reset()
        assert ag.epsilon == 1.0


class TestGetOptimalPath:
    def test_path_starts_at_start(self, ag: QLearningAgent) -> None:
        g = Grid(4, 4, REWARDS, max_steps=20)
        g.set_cell(0, 0, CellType.START)
        g.set_cell(3, 3, CellType.GOAL)
        path = ag.get_optimal_path(g, max_steps=50)
        assert path[0] == (0, 0)

    def test_path_non_empty(self, ag: QLearningAgent) -> None:
        g = Grid(4, 4, REWARDS, max_steps=20)
        g.set_cell(0, 0, CellType.START)
        g.set_cell(3, 3, CellType.GOAL)
        path = ag.get_optimal_path(g)
        assert len(path) >= 1
