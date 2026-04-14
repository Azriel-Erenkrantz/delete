"""main.py — pygame application entry point."""

from __future__ import annotations

import sys

import pygame

from drone_rl.constants import (
    COLOR_PANEL_BG,
    COLOR_TEXT_MUTED,
    COLOR_TITLE,
    CONFIG_PATH,
)
from drone_rl.gui.input_handler import InputHandler
from drone_rl.gui.layout import (
    PAD,
    PANEL_W,
    build_action_buttons,
    build_speed_buttons,
    draw_section_label,
    setup_default_grid,
)
from drone_rl.gui.renderer import _CELL_COLORS, GridRenderer
from drone_rl.gui.stats_panel import StatsPanel
from drone_rl.gui.tool_palette import ToolPalette
from drone_rl.sdk.sdk import DroneRLSDK
from drone_rl.shared.config import ConfigManager


def main() -> None:
    """Initialise pygame and run the application loop."""
    pygame.init()
    cfg = ConfigManager(CONFIG_PATH)
    sdk = DroneRLSDK(cfg)

    cell = cfg.grid["cell_size_px"]
    rows, cols = cfg.grid["rows"], cfg.grid["cols"]
    fps = cfg.gui["fps"]
    grid_w, grid_h = cols * cell, rows * cell
    win_w, win_h = grid_w + PANEL_W, max(grid_h, 720)

    screen = pygame.display.set_mode((win_w, win_h))
    pygame.display.set_caption(cfg.gui["window_title"])

    setup_default_grid(sdk, rows, cols)
    sdk.grid.reset()

    renderer = GridRenderer(screen, sdk.grid, cell)
    panel_x = grid_w

    y_actions = 48
    y_speed = y_actions + 2 * (30 + 6) + 18
    y_tools_lbl = y_speed + 26 + 18
    palette = ToolPalette(panel_x + PAD, y_tools_lbl + 22, PANEL_W - 2 * PAD)
    y_stats = y_tools_lbl + 22 + palette.total_height + 14

    action_btns = build_action_buttons(sdk, renderer, panel_x, y_actions)
    speed_btns = build_speed_buttons(sdk, panel_x, y_speed)
    stats = StatsPanel(screen, sdk.stats, x=panel_x, y=y_stats,
                       width=PANEL_W, height=win_h - y_stats - 8)

    def paint_cell(row: int, col: int) -> None:
        sdk.set_cell(row, col, palette.selected_type)

    def on_hover(cell_rc: tuple[int, int] | None) -> None:
        if cell_rc is None:
            renderer.set_hover(None)
        else:
            renderer.set_hover(cell_rc, _CELL_COLORS[palette.selected_type])

    handler = InputHandler(
        buttons=action_btns + speed_btns,
        on_cell_click=paint_cell,
        cell_size=cell, grid_rows=rows, grid_cols=cols,
        on_palette_click=palette.handle_click,
        on_hover_cell=on_hover,
    )

    f_btn = pygame.font.SysFont("segoeui", 13, bold=True)
    f_title = pygame.font.SysFont("segoeui", 20, bold=True)
    f_sub = pygame.font.SysFont("segoeui", 11)
    f_sec = pygame.font.SysFont("segoeui", 11, bold=True)
    clock = pygame.time.Clock()
    episode = 0
    running = True

    while running:
        running = handler.handle_events()
        latest = sdk.stats.latest()
        if latest:
            episode = latest.episode

        renderer.draw()
        pygame.draw.rect(screen, COLOR_PANEL_BG, (panel_x, 0, PANEL_W, win_h))
        screen.blit(f_title.render("Drone RL", True, COLOR_TITLE),
                    (panel_x + PAD, 10))
        screen.blit(f_sub.render("Q-Learning Navigator", True,
                                 COLOR_TEXT_MUTED), (panel_x + PAD, 34))

        avail = PANEL_W - 2 * PAD
        draw_section_label(screen, f_sec, "Actions",
                           panel_x + PAD, y_actions - 18, avail)
        draw_section_label(screen, f_sec, "Animation speed",
                           panel_x + PAD, y_speed - 18, avail)
        draw_section_label(screen, f_sec,
                           "Obstacles (pick a tool, click a cell)",
                           panel_x + PAD, y_tools_lbl, avail)

        handler.draw_buttons(screen, f_btn)
        palette.draw(screen)
        stats.draw(episode, sdk.agent.epsilon, sdk.is_training)

        pygame.display.flip()
        clock.tick(fps)

    pygame.quit()
    sys.exit(0)


if __name__ == "__main__":
    main()
