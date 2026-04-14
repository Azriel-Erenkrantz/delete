"""GridRenderer — pygame draw calls for the grid, drone, and path."""

from __future__ import annotations

import pygame

from drone_rl.constants import (
    COLOR_BACKGROUND,
    COLOR_BUILDING,
    COLOR_DRONE,
    COLOR_EMPTY,
    COLOR_GOAL,
    COLOR_GRID_LINE,
    COLOR_PATH,
    COLOR_START,
    COLOR_TEXT_DARK,
    COLOR_TRAP,
    COLOR_WIND,
)
from drone_rl.environment.cell import CellType
from drone_rl.environment.grid import Grid

_CELL_COLORS: dict[CellType, tuple[int, int, int]] = {
    CellType.EMPTY: COLOR_EMPTY,
    CellType.START: COLOR_START,
    CellType.GOAL: COLOR_GOAL,
    CellType.BUILDING: COLOR_BUILDING,
    CellType.TRAP: COLOR_TRAP,
    CellType.WIND: COLOR_WIND,
}

_CELL_LABELS: dict[CellType, str] = {
    CellType.START: "A",
    CellType.GOAL: "B",
    CellType.BUILDING: "",
    CellType.TRAP: "✕",
    CellType.WIND: "~",
}


class GridRenderer:
    """Draw the grid, drone position, and optimal path using pygame."""

    def __init__(
        self,
        surface: pygame.Surface,
        grid: Grid,
        cell_size: int,
        offset_x: int = 0,
        offset_y: int = 0,
    ) -> None:
        """Attach renderer to *surface* and *grid*."""
        self._surface = surface
        self._grid = grid
        self._cell = cell_size
        self._ox = offset_x
        self._oy = offset_y
        self._font = pygame.font.SysFont("segoeui", max(12, cell_size // 3))
        self._path: list[tuple[int, int]] = []

    # ── Public ────────────────────────────────────────────────────────────────

    def set_path(self, path: list[tuple[int, int]]) -> None:
        """Store the optimal path for overlay rendering."""
        self._path = path

    def draw(self) -> None:
        """Redraw the entire grid onto the surface."""
        self._surface.fill(COLOR_BACKGROUND)
        self._draw_cells()
        self._draw_path()
        self._draw_drone()
        self._draw_grid_lines()

    # ── Internal ──────────────────────────────────────────────────────────────

    def _cell_rect(self, row: int, col: int) -> pygame.Rect:
        return pygame.Rect(
            self._ox + col * self._cell,
            self._oy + row * self._cell,
            self._cell,
            self._cell,
        )

    def _draw_cells(self) -> None:
        for r in range(self._grid.rows):
            for c in range(self._grid.cols):
                ct = self._grid.get_cell(r, c)
                rect = self._cell_rect(r, c)
                pygame.draw.rect(self._surface, _CELL_COLORS[ct], rect)
                label = _CELL_LABELS.get(ct, "")
                if label:
                    txt = self._font.render(label, True, COLOR_TEXT_DARK)
                    self._surface.blit(
                        txt,
                        (rect.centerx - txt.get_width() // 2,
                         rect.centery - txt.get_height() // 2),
                    )

    def _draw_path(self) -> None:
        if len(self._path) < 2:
            return
        radius = max(4, self._cell // 8)
        for row, col in self._path[1:-1]:
            rect = self._cell_rect(row, col)
            pygame.draw.circle(
                self._surface, COLOR_PATH, rect.center, radius
            )

    def _draw_drone(self) -> None:
        state = self._grid.state
        rect = self._cell_rect(state.row, state.col)
        radius = max(6, self._cell // 4)
        pygame.draw.circle(self._surface, COLOR_DRONE, rect.center, radius)

    def _draw_grid_lines(self) -> None:
        w = self._grid.cols * self._cell
        h = self._grid.rows * self._cell
        for r in range(self._grid.rows + 1):
            y = self._oy + r * self._cell
            pygame.draw.line(
                self._surface, COLOR_GRID_LINE,
                (self._ox, y), (self._ox + w, y)
            )
        for c in range(self._grid.cols + 1):
            x = self._ox + c * self._cell
            pygame.draw.line(
                self._surface, COLOR_GRID_LINE,
                (x, self._oy), (x, self._oy + h)
            )
