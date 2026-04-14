"""Panel layout helpers: action/speed buttons + default grid."""

from __future__ import annotations

import pygame

from drone_rl.constants import COLOR_PANEL_DIVIDER, COLOR_TEXT_MUTED
from drone_rl.environment.cell import CellType
from drone_rl.gui.input_handler import Button
from drone_rl.gui.renderer import GridRenderer
from drone_rl.sdk.sdk import DroneRLSDK

PANEL_W = 400
PAD = 12
SPEEDS: list[tuple[str, int]] = [
    ("Slow", 200), ("Normal", 60), ("Fast", 15), ("Max", 0),
]


def setup_default_grid(sdk: DroneRLSDK, rows: int, cols: int) -> None:
    """Place start, goal, and a handful of default obstacles."""
    sdk.grid.set_cell(0, 0, CellType.START)
    sdk.grid.set_cell(rows - 1, cols - 1, CellType.GOAL)
    for c in range(1, cols - 1):
        if c != 4:
            sdk.grid.set_cell(3, c, CellType.BUILDING)
    for c in range(1, cols - 2):
        if c != 7:
            sdk.grid.set_cell(6, c, CellType.BUILDING)
    sdk.grid.set_cell(2, 7, CellType.TRAP)
    sdk.grid.set_cell(7, 2, CellType.TRAP)
    sdk.grid.set_cell(1, 5, CellType.WIND)
    sdk.grid.set_cell(5, 8, CellType.WIND)


def build_action_buttons(sdk: DroneRLSDK, renderer: GridRenderer,
                         panel_x: int, y: int) -> list[Button]:
    """Primary buttons: Train / Stop / Reset / Show Path / Save (3 + 2)."""
    def train() -> None:
        if not sdk.is_training:
            sdk.reset()
            renderer.set_path([])
            sdk.run_training()

    def reset() -> None:
        sdk.stop_training()
        sdk.reset()
        renderer.set_path([])

    def show_path() -> None:
        if not sdk.is_training:
            renderer.set_path(sdk.get_optimal_path())

    def save() -> None:
        sdk.save_q_table()
        sdk.save_results()

    specs = [("Train", train), ("Stop", sdk.stop_training), ("Reset", reset),
             ("Show Path", show_path), ("Save", save)]
    bw, bh, gap = 116, 30, 6
    w_avail = PANEL_W - 2 * PAD
    per_row = 3
    buttons = []
    for i, (lbl, cb) in enumerate(specs):
        row, col = divmod(i, per_row)
        row_count = min(per_row, len(specs) - row * per_row)
        row_w = row_count * bw + (row_count - 1) * gap
        start_x = panel_x + (w_avail - row_w) // 2 + PAD
        rect = pygame.Rect(start_x + col * (bw + gap),
                           y + row * (bh + gap), bw, bh)
        buttons.append(Button(label=lbl, rect=rect, callback=cb))
    return buttons


def build_speed_buttons(sdk: DroneRLSDK,
                        panel_x: int, y: int) -> list[Button]:
    """Four speed presets; active one highlighted."""
    bw, bh, gap = 86, 26, 6
    total_w = 4 * bw + 3 * gap
    start_x = panel_x + (PANEL_W - total_w) // 2
    group: list[Button] = []

    def make_cb(ms: int, idx: int):
        def _cb() -> None:
            sdk.set_step_delay(ms)
            for j, b in enumerate(group):
                b.is_active = (j == idx)
        return _cb

    for i, (lbl, ms) in enumerate(SPEEDS):
        rect = pygame.Rect(start_x + i * (bw + gap), y, bw, bh)
        btn = Button(label=lbl, rect=rect, callback=make_cb(ms, i))
        btn.is_active = sdk.step_delay_ms == ms
        group.append(btn)
    return group


def draw_section_label(surface: pygame.Surface, font: pygame.font.Font,
                       text: str, x: int, y: int, width: int) -> None:
    """Small uppercase section header with an underline divider."""
    img = font.render(text.upper(), True, COLOR_TEXT_MUTED)
    surface.blit(img, (x, y))
    pygame.draw.line(surface, COLOR_PANEL_DIVIDER,
                     (x, y + 18), (x + width, y + 18), 1)
