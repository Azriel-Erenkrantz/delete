"""InputHandler — mouse and keyboard event dispatch."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field

import pygame

from drone_rl.constants import COLOR_BUTTON, COLOR_BUTTON_HOVER, COLOR_TEXT


@dataclass
class Button:
    """A clickable rectangle with a label."""

    label: str
    rect: pygame.Rect
    callback: Callable[[], None]
    enabled: bool = True
    _hovered: bool = field(default=False, repr=False)

    def draw(self, surface: pygame.Surface, font: pygame.font.Font) -> None:
        """Render button onto *surface*."""
        color = COLOR_BUTTON_HOVER if self._hovered else COLOR_BUTTON
        if not self.enabled:
            color = (100, 100, 100)
        pygame.draw.rect(surface, color, self.rect, border_radius=6)
        text = font.render(self.label, True, COLOR_TEXT)
        surface.blit(
            text,
            (
                self.rect.centerx - text.get_width() // 2,
                self.rect.centery - text.get_height() // 2,
            ),
        )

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
    """Translate pygame events into SDK calls."""

    def __init__(
        self,
        buttons: list[Button],
        on_cell_click: Callable[[int, int], None],
        cell_size: int,
        grid_rows: int,
        grid_cols: int,
        grid_offset_x: int = 0,
        grid_offset_y: int = 0,
    ) -> None:
        """Initialise with button list and cell-click callback."""
        self._buttons = buttons
        self._on_cell_click = on_cell_click
        self._cell_size = cell_size
        self._grid_rows = grid_rows
        self._grid_cols = grid_cols
        self._grid_ox = grid_offset_x
        self._grid_oy = grid_offset_y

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
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                clicked_button = any(
                    btn.handle_click(event.pos) for btn in self._buttons
                )
                if not clicked_button:
                    self._handle_grid_click(event.pos)
        return True

    def draw_buttons(
        self, surface: pygame.Surface, font: pygame.font.Font
    ) -> None:
        """Draw all buttons onto *surface*."""
        for btn in self._buttons:
            btn.draw(surface, font)

    def _handle_grid_click(self, pos: tuple[int, int]) -> None:
        """Convert pixel position to grid cell and fire callback."""
        x, y = pos[0] - self._grid_ox, pos[1] - self._grid_oy
        if x < 0 or y < 0:
            return
        col, row = x // self._cell_size, y // self._cell_size
        if row >= self._grid_rows or col >= self._grid_cols:
            return
        self._on_cell_click(row, col)
