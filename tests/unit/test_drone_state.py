"""Unit tests for DroneState dataclass."""

from drone_rl.environment.drone_state import DroneState


class TestDroneStateCreation:
    def test_at_factory(self) -> None:
        s = DroneState.at(2, 3)
        assert s.row == 2
        assert s.col == 3
        assert s.done is False
        assert s.total_reward == 0.0
        assert s.steps == 0

    def test_position_tuple(self) -> None:
        s = DroneState.at(1, 4)
        assert s.position == (1, 4)


class TestDroneStateFlatIndex:
    def test_flat_index_top_left(self) -> None:
        assert DroneState.at(0, 0).to_flat_index(10) == 0

    def test_flat_index_bottom_right(self) -> None:
        assert DroneState.at(9, 9).to_flat_index(10) == 99

    def test_flat_index_middle(self) -> None:
        assert DroneState.at(3, 5).to_flat_index(10) == 35


class TestDroneStateMutation:
    def test_move_to(self) -> None:
        s = DroneState.at(0, 0)
        s.move_to(5, 7)
        assert s.row == 5
        assert s.col == 7

    def test_add_reward(self) -> None:
        s = DroneState.at(0, 0)
        s.add_reward(-1.0)
        assert s.total_reward == -1.0
        assert s.steps == 1
        s.add_reward(10.0)
        assert s.total_reward == 9.0
        assert s.steps == 2

    def test_finish_done(self) -> None:
        s = DroneState.at(0, 0)
        s.finish()
        assert s.done is True
        assert s.truncated is False

    def test_finish_truncated(self) -> None:
        s = DroneState.at(0, 0)
        s.finish(truncated=True)
        assert s.done is True
        assert s.truncated is True
