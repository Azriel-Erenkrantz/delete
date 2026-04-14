"""Unit tests for CellType enum."""


from drone_rl.environment.cell import CellType


class TestCellTypeProperties:
    def test_goal_is_terminal(self) -> None:
        assert CellType.GOAL.is_terminal is True

    def test_trap_is_terminal(self) -> None:
        assert CellType.TRAP.is_terminal is True

    def test_empty_not_terminal(self) -> None:
        assert CellType.EMPTY.is_terminal is False

    def test_start_not_terminal(self) -> None:
        assert CellType.START.is_terminal is False

    def test_building_not_passable(self) -> None:
        assert CellType.BUILDING.is_passable is False

    def test_building_blocks_movement(self) -> None:
        assert CellType.BUILDING.blocks_movement is True

    def test_empty_passable(self) -> None:
        assert CellType.EMPTY.is_passable is True

    def test_trap_passable(self) -> None:
        assert CellType.TRAP.is_passable is True

    def test_wind_passable(self) -> None:
        assert CellType.WIND.is_passable is True


class TestCellTypeCycle:
    def test_empty_cycles_to_building(self) -> None:
        assert CellType.EMPTY.next_type() is CellType.BUILDING

    def test_cycle_wraps_around(self) -> None:
        current = CellType.EMPTY
        cycle_order = [CellType.EMPTY]
        for _ in range(5):
            current = current.next_type()
            cycle_order.append(current)
        # After 6 iterations we return to start
        assert current.next_type() is CellType.EMPTY

    def test_all_types_in_cycle(self) -> None:
        visited = set()
        current = CellType.EMPTY
        for _ in range(6):
            visited.add(current)
            current = current.next_type()
        assert len(visited) == 6


class TestCellTypeValues:
    def test_value_strings(self) -> None:
        assert CellType.EMPTY.value == "empty"
        assert CellType.GOAL.value == "goal"
        assert CellType.BUILDING.value == "building"
