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


def _make_buttons(
    sdk: DroneRLSDK,
    renderer: GridRenderer,
    panel_x: int,
) -> list[Button]:
    """Create the five control buttons."""
    bw, bh, bx, gap = 140, 36, panel_x + 10, 48
    by = 220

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
        Button(
            label=lbl,
            rect=pygame.Rect(bx, by + i * gap, bw, bh),
            callback=cb,
        )
        for i, (lbl, cb) in enumerate(specs)
    ]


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
    render_every: int = gui_cfg["training_render_every_n"]

    grid_w = cols * cell_size
    grid_h = rows * cell_size
    win_w = grid_w + panel_w
    win_h = max(grid_h, 500)

    screen = pygame.display.set_mode((win_w, win_h))
    pygame.display.set_caption(gui_cfg["window_title"])

    renderer = GridRenderer(screen, sdk.grid, cell_size)
    panel = StatsPanel(screen, sdk.stats, grid_w, 0, panel_w, win_h)
    buttons = _make_buttons(sdk, renderer, grid_w)
    handler = InputHandler(
        buttons=buttons,
        on_cell_click=sdk.cycle_cell,
        cell_size=cell_size,
    )

    font = pygame.font.SysFont("segoeui", 14)
    clock = pygame.time.Clock()
    episode = 0
    running = True

    # Set default start/goal cells
    sdk.grid.set_cell(0, 0, CellType.START)
    sdk.grid.set_cell(rows - 1, cols - 1, CellType.GOAL)

    while running:
        running = handler.handle_events()

        latest = sdk.stats.latest()
        if latest:
            episode = latest.episode

        if sdk.is_training and episode % render_every == 0 or not sdk.is_training:
            renderer.draw()

        # Panel background
        pygame.draw.rect(screen, COLOR_PANEL_BG, (grid_w, 0, panel_w, win_h))
        epsilon = sdk.agent.epsilon
        panel.draw(episode, epsilon)
        handler.draw_buttons(screen, font)

        pygame.display.flip()
        clock.tick(fps)

    pygame.quit()
    sys.exit(0)


if __name__ == "__main__":
    main()
