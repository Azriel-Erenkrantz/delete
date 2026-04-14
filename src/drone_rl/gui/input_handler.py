"""InputHandler — mouse and keyboard event dispatch."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field

import pygame

from drone_rl.constants import (
    COLOR_ACCENT,
    COLOR_BUTTON,
    COLOR_BUTTON_HOVER,
    COLOR_TEXT,
)


@dataclass
class Button:
    """A clickable rectangle with a label."""

    label: str
    rect: pygame.Rect
    callback: Callable[[], None]
    enabled: bool = True
    is_active: bool = False
    _hovered: bool = field(default=False, repr=False)

    def draw(self, surface: pygame.Surface, font: pygame.font.Font) -> None:
        """Render button onto *surface*."""
        if self.is_active:
            color = COLOR_ACCENT
        elif self._hovered and self.enabled:
            color = COLOR_BUTTON_HOVER
        else:
            color = COLOR_BUTTON
        if not self.enabled:
            color = (60, 62, 70)
        pygame.draw.rect(surface, color, self.rect, border_radius=6)
        text = font.render(self.label, True, COLOR_TEXT)
        surface.blit(text, (
            self.rect.centerx - text.get_width() // 2,
            self.rect.centery - text.get_height() // 2,
        ))

    def handle_motion(self, pos: tuple[int, int]) -> None:
        """Update hover state."""
        self._hovered = self.rect.collidepoint(pos)

    def handle_click(self, pos: tuple[int, int]) -> bool:
        """Fire callback if pos inside rect and button is enabled."""
        if self.enabled and self.rect.collidepoint(pos):
            self.callback()
            return True
        return False


class InputHandler:
    """Translate pygame events into button/palette/grid callbacks."""

    def __init__(
        self,
        buttons: list[Button],
        on_cell_click: Callable[[int, int], None],
        cell_size: int,
        grid_rows: int,
        grid_cols: int,
        grid_offset_x: int = 0,
        grid_offset_y: int = 0,
        on_palette_click: Callable[[tuple[int, int]], bool] | None = None,
        on_hover_cell: Callable[[tuple[int, int] | None], None] | None = None,
    ) -> None:
        """Initialise with button list, grid callback, and optional palette/hover hooks."""
        self._buttons = buttons
        self._on_cell_click = on_cell_click
        self._cell_size = cell_size
        self._grid_rows = grid_rows
        self._grid_cols = grid_cols
        self._grid_ox = grid_offset_x
        self._grid_oy = grid_offset_y
        self._on_palette_click = on_palette_click
        self._on_hover_cell = on_hover_cell

    def handle_events(self) -> bool:
        """Process all pending pygame events; return False to quit."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                return False
            if event.type == pygame.MOUSEMOTION:
                for btn in self._buttons:
                    btn.handle_motion(event.pos)
                if self._on_hover_cell:
                    self._on_hover_cell(self._cell_at(event.pos))
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if any(btn.handle_click(event.pos) for btn in self._buttons):
                    continue
                if self._on_palette_click and self._on_palette_click(event.pos):
                    continue
                cell = self._cell_at(event.pos)
                if cell is not None:
                    self._on_cell_click(*cell)
        return True

    def draw_buttons(self, surface: pygame.Surface,
                     font: pygame.font.Font) -> None:
        """Draw all buttons onto *surface*."""
        for btn in self._buttons:
            btn.draw(surface, font)

    def _cell_at(self, pos: tuple[int, int]) -> tuple[int, int] | None:
        """Translate a pixel position to (row, col) or None if out of bounds."""
        x, y = pos[0] - self._grid_ox, pos[1] - self._grid_oy
        if x < 0 or y < 0:
            return None
        col, row = x // self._cell_size, y // self._cell_size
        if row >= self._grid_rows or col >= self._grid_cols:
            return None
        return (row, col)
