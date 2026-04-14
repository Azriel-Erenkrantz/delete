"""main.py — pygame application entry point."""

from __future__ import annotations

import sys

import pygame

from drone_rl.constants import COLOR_PANEL_BG, CONFIG_PATH
from drone_rl.environment.cell import CellType
from drone_rl.gui.input_handler import Button, InputHandler
from drone_rl.gui.renderer import GridRenderer
from drone_rl.gui.stats_panel import StatsPanel
from drone_rl.sdk.sdk import DroneRLSDK
from drone_rl.shared.config import ConfigManager

# ── Button layout constants ───────────────────────────────────────────────────
_BTN_W, _BTN_H, _BTN_GAP = 140, 34, 10


def _make_buttons(
    sdk: DroneRLSDK,
    renderer: GridRenderer,
    panel_x: int,
) -> list[Button]:
    """Create the five control buttons at the top of the stats panel."""
    bx = panel_x + (320 - _BTN_W) // 2  # horizontally centred in panel

    def _btn_rect(index: int) -> pygame.Rect:
        return pygame.Rect(bx, 8 + index * (_BTN_H + _BTN_GAP), _BTN_W, _BTN_H)

    def train() -> None:
        if not sdk.is_training:
            sdk.reset()
            renderer.set_path([])
            sdk.run_training()

    def stop() -> None:
        sdk.stop_training()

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

    specs = [
        ("Train", train),
        ("Stop", stop),
        ("Reset", reset),
        ("Show Path", show_path),
        ("Save", save),
    ]
    return [
        Button(label=lbl, rect=_btn_rect(i), callback=cb)
        for i, (lbl, cb) in enumerate(specs)
    ]


def _setup_default_grid(sdk: DroneRLSDK, rows: int, cols: int) -> None:
    """Place start, goal, and a handful of default obstacles."""
    sdk.grid.set_cell(0, 0, CellType.START)
    sdk.grid.set_cell(rows - 1, cols - 1, CellType.GOAL)

    # Default buildings  (horizontal wall with a gap)
    for c in range(1, cols - 1):
        if c != 4:
            sdk.grid.set_cell(3, c, CellType.BUILDING)

    # A second wall further down
    for c in range(1, cols - 2):
        if c != 7:
            sdk.grid.set_cell(6, c, CellType.BUILDING)

    # A couple of traps
    sdk.grid.set_cell(2, 7, CellType.TRAP)
    sdk.grid.set_cell(7, 2, CellType.TRAP)

    # Two wind cells
    sdk.grid.set_cell(1, 5, CellType.WIND)
    sdk.grid.set_cell(5, 8, CellType.WIND)


def main() -> None:
    """Initialise pygame and run the application loop."""
    pygame.init()
    cfg = ConfigManager(CONFIG_PATH)
    sdk = DroneRLSDK(cfg)

    gui_cfg = cfg.gui
    cell_size: int = cfg.grid["cell_size_px"]
    rows: int = cfg.grid["rows"]
    cols: int = cfg.grid["cols"]
    panel_w: int = gui_cfg["stats_panel_width"]
    fps: int = gui_cfg["fps"]

    grid_w = cols * cell_size
    grid_h = rows * cell_size
    win_w = grid_w + panel_w
    win_h = max(grid_h, 600)

    # Buttons occupy the top portion of the panel; stats+chart go below
    buttons_bottom = 8 + 5 * (_BTN_H + _BTN_GAP)   # ≈ 230 px
    stats_y = buttons_bottom + 4

    screen = pygame.display.set_mode((win_w, win_h))
    pygame.display.set_caption(gui_cfg["window_title"])

    _setup_default_grid(sdk, rows, cols)
    sdk.grid.reset()

    renderer = GridRenderer(screen, sdk.grid, cell_size)
    panel = StatsPanel(
        screen, sdk.stats,
        x=grid_w, y=stats_y,
        width=panel_w, height=win_h - stats_y,
    )
    buttons = _make_buttons(sdk, renderer, grid_w)
    handler = InputHandler(
        buttons=buttons,
        on_cell_click=sdk.cycle_cell,
        cell_size=cell_size,
        grid_rows=rows,
        grid_cols=cols,
    )

    font = pygame.font.SysFont("segoeui", 14)
    clock = pygame.time.Clock()
    episode = 0
    running = True

    while running:
        running = handler.handle_events()

        latest = sdk.stats.latest()
        if latest:
            episode = latest.episode

        # Always render the grid so the drone animates live during training
        renderer.draw()

        # Panel background strip
        pygame.draw.rect(screen, COLOR_PANEL_BG, (grid_w, 0, panel_w, win_h))
        panel.draw(episode, sdk.agent.epsilon, sdk.is_training)
        handler.draw_buttons(screen, font)

        pygame.display.flip()
        clock.tick(fps)

    pygame.quit()
    sys.exit(0)


if __name__ == "__main__":
    main()
