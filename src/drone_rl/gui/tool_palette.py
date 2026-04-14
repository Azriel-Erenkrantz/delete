"""ToolPalette — selectable obstacle tools with color swatches + descriptions."""

from __future__ import annotations

from dataclasses import dataclass

import pygame

from drone_rl.constants import (
    COLOR_ACCENT,
    COLOR_BUILDING,
    COLOR_EMPTY,
    COLOR_GOAL,
    COLOR_PANEL_SECTION,
    COLOR_START,
    COLOR_TEXT,
    COLOR_TEXT_MUTED,
    COLOR_TRAP,
    COLOR_WIND,
)
from drone_rl.environment.cell import CellType


@dataclass(frozen=True)
class ToolSpec:
    """One entry in the tool palette."""

    cell_type: CellType
    name: str
    description: str
    color: tuple[int, int, int]


_TOOLS: list[ToolSpec] = [
    ToolSpec(CellType.EMPTY, "Erase", "Clear / remove cell content",
             COLOR_EMPTY),
    ToolSpec(CellType.BUILDING, "Building", "Impassable wall",
             COLOR_BUILDING),
    ToolSpec(CellType.TRAP, "Trap", "Terminal penalty (-100)",
             COLOR_TRAP),
    ToolSpec(CellType.WIND, "Wind", "Directional penalty (-2)",
             COLOR_WIND),
    ToolSpec(CellType.START, "Start (A)", "Drone spawn point",
             COLOR_START),
    ToolSpec(CellType.GOAL, "Goal (B)", "Episode target (+10)",
             COLOR_GOAL),
]


class ToolPalette:
    """Vertical radio-style selector: click a tool, then paint cells with it."""

    def __init__(self, x: int, y: int, width: int, item_h: int = 34) -> None:
        """Place palette at *(x, y)* with the given *width*."""
        self._x, self._y = x, y
        self._w = width
        self._ih = item_h
        self._selected = 1  # default: Building
        self._font_name = pygame.font.SysFont("segoeui", 13, bold=True)
        self._font_desc = pygame.font.SysFont("segoeui", 11)

    @property
    def selected_type(self) -> CellType:
        """The CellType the user most recently picked."""
        return _TOOLS[self._selected].cell_type

    @property
    def total_height(self) -> int:
        """Total pixel height needed to render all tool rows."""
        return len(_TOOLS) * self._ih

    def _row_rect(self, i: int) -> pygame.Rect:
        return pygame.Rect(self._x, self._y + i * self._ih,
                           self._w, self._ih - 4)

    def handle_click(self, pos: tuple[int, int]) -> bool:
        """Return True if *pos* hit one of the tool rows."""
        for i in range(len(_TOOLS)):
            if self._row_rect(i).collidepoint(pos):
                self._selected = i
                return True
        return False

    def draw(self, surface: pygame.Surface) -> None:
        """Render every tool row onto *surface*."""
        for i, tool in enumerate(_TOOLS):
            rect = self._row_rect(i)
            selected = i == self._selected
            bg = COLOR_ACCENT if selected else COLOR_PANEL_SECTION
            pygame.draw.rect(surface, bg, rect, border_radius=6)

            swatch = pygame.Rect(rect.x + 8, rect.y + 7, 18, 18)
            pygame.draw.rect(surface, tool.color, swatch, border_radius=4)
            pygame.draw.rect(surface, (255, 255, 255), swatch,
                             width=1, border_radius=4)

            name_img = self._font_name.render(tool.name, True, COLOR_TEXT)
            surface.blit(name_img, (rect.x + 34, rect.y + 3))

            desc_color = COLOR_TEXT if selected else COLOR_TEXT_MUTED
            desc_img = self._font_desc.render(tool.description, True,
                                              desc_color)
            surface.blit(desc_img, (rect.x + 34, rect.y + 18))
