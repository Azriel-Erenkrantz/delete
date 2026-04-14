"""GridRenderer — pygame draw calls for the grid, drone, trail, and path."""

from __future__ import annotations

from collections import deque

import pygame

from drone_rl.constants import (
    COLOR_BACKGROUND,
    COLOR_BUILDING,
    COLOR_DRONE,
    COLOR_DRONE_RING,
    COLOR_EMPTY,
    COLOR_GOAL,
    COLOR_GRID_LINE,
    COLOR_PATH,
    COLOR_START,
    COLOR_TEXT_DARK,
    COLOR_TRAIL,
    COLOR_TRAP,
    COLOR_WIND,
)
from drone_rl.environment.cell import CellType
from drone_rl.environment.grid import Grid

_CELL_COLORS: dict[CellType, tuple[int, int, int]] = {
    CellType.EMPTY: COLOR_EMPTY, CellType.START: COLOR_START,
    CellType.GOAL: COLOR_GOAL, CellType.BUILDING: COLOR_BUILDING,
    CellType.TRAP: COLOR_TRAP, CellType.WIND: COLOR_WIND,
}
_CELL_LABELS: dict[CellType, str] = {
    CellType.START: "A", CellType.GOAL: "B",
    CellType.TRAP: "X", CellType.WIND: "~"}


class GridRenderer:
    """Draw the grid, live drone position, recent trail, and optimal path."""

    def __init__(self, surface: pygame.Surface, grid: Grid,
                 cell_size: int, offset_x: int = 0, offset_y: int = 0) -> None:
        """Attach renderer to *surface* and *grid*."""
        self._surface, self._grid = surface, grid
        self._cell = cell_size
        self._ox, self._oy = offset_x, offset_y
        self._font = pygame.font.SysFont(
            "segoeui", max(12, cell_size // 3), bold=True)
        self._path: list[tuple[int, int]] = []
        self._trail: deque[tuple[int, int]] = deque(maxlen=14)
        self._last_steps = 0
        self._hover: tuple[int, int] | None = None
        self._hover_color: tuple[int, int, int] | None = None

    def set_path(self, path: list[tuple[int, int]]) -> None:
        """Store the optimal path for overlay rendering."""
        self._path = path

    def set_hover(self, cell: tuple[int, int] | None,
                  color: tuple[int, int, int] | None = None) -> None:
        """Set currently hovered cell (for tool preview overlay)."""
        self._hover = cell
        self._hover_color = color

    def draw(self) -> None:
        """Redraw the entire grid onto the surface."""
        self._update_trail()
        self._surface.fill(COLOR_BACKGROUND, rect=pygame.Rect(
            self._ox, self._oy,
            self._grid.cols * self._cell, self._grid.rows * self._cell))
        self._draw_cells()
        self._draw_hover()
        self._draw_path()
        self._draw_trail()
        self._draw_drone()
        self._draw_grid_lines()

    def _update_trail(self) -> None:
        s = self._grid.state
        if s.steps < self._last_steps:
            self._trail.clear()
        self._last_steps = s.steps
        if not self._trail or self._trail[-1] != (s.row, s.col):
            self._trail.append((s.row, s.col))

    def _cell_rect(self, row: int, col: int) -> pygame.Rect:
        return pygame.Rect(self._ox + col * self._cell,
                           self._oy + row * self._cell,
                           self._cell, self._cell)

    def _draw_cells(self) -> None:
        for r in range(self._grid.rows):
            for c in range(self._grid.cols):
                ct = self._grid.get_cell(r, c)
                rect = self._cell_rect(r, c)
                pygame.draw.rect(self._surface, _CELL_COLORS[ct], rect)
                lbl = _CELL_LABELS.get(ct, "")
                if not lbl:
                    continue
                txt = self._font.render(lbl, True, COLOR_TEXT_DARK)
                self._surface.blit(txt, (rect.centerx - txt.get_width() // 2,
                                         rect.centery - txt.get_height() // 2))

    def _draw_hover(self) -> None:
        if not self._hover or not self._hover_color:
            return
        rect = self._cell_rect(*self._hover)
        overlay = pygame.Surface((rect.w, rect.h), pygame.SRCALPHA)
        overlay.fill((*self._hover_color, 110))
        self._surface.blit(overlay, rect.topleft)
        pygame.draw.rect(self._surface, self._hover_color, rect, width=2)

    def _draw_path(self) -> None:
        if len(self._path) < 2:
            return
        radius = max(4, self._cell // 8)
        for row, col in self._path[1:-1]:
            pygame.draw.circle(self._surface, COLOR_PATH,
                               self._cell_rect(row, col).center, radius)

    def _draw_trail(self) -> None:
        if len(self._trail) < 2:
            return
        n = len(self._trail)
        radius = max(3, self._cell // 6)
        for i, (r, c) in enumerate(list(self._trail)[:-1]):
            alpha = int(40 + 160 * (i / max(1, n - 1)))
            rect = self._cell_rect(r, c)
            surf = pygame.Surface((rect.w, rect.h), pygame.SRCALPHA)
            pygame.draw.circle(surf, (*COLOR_TRAIL, alpha),
                               (rect.w // 2, rect.h // 2), radius)
            self._surface.blit(surf, rect.topleft)

    def _draw_drone(self) -> None:
        s = self._grid.state
        c = self._cell_rect(s.row, s.col).center
        r = max(7, self._cell // 3)
        pygame.draw.circle(self._surface, COLOR_DRONE_RING, c, r + 2)
        pygame.draw.circle(self._surface, COLOR_DRONE, c, r)
        pygame.draw.circle(self._surface, (255, 255, 255), c, max(2, r // 3))

    def _draw_grid_lines(self) -> None:
        w, h = self._grid.cols * self._cell, self._grid.rows * self._cell
        for r in range(self._grid.rows + 1):
            y = self._oy + r * self._cell
            pygame.draw.line(self._surface, COLOR_GRID_LINE,
                             (self._ox, y), (self._ox + w, y))
        for c in range(self._grid.cols + 1):
            x = self._ox + c * self._cell
            pygame.draw.line(self._surface, COLOR_GRID_LINE,
                             (x, self._oy), (x, self._oy + h))
