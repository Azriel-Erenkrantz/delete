"""StatsPanel — live status text + reward convergence chart."""

from __future__ import annotations

import io

import matplotlib
import pygame

from drone_rl.constants import (
    COLOR_ACCENT,
    COLOR_PANEL_BG,
    COLOR_PANEL_SECTION,
    COLOR_SUCCESS,
    COLOR_TEXT,
    COLOR_TEXT_MUTED,
)
from drone_rl.shared.stats_collector import StatsCollector

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402


class StatsPanel:
    """Render status lines then a matplotlib reward chart inside a rect."""

    def __init__(self, surface: pygame.Surface, stats: StatsCollector,
                 x: int, y: int, width: int, height: int) -> None:
        """Bind panel to surface region starting at *(x, y)*."""
        self._surface = surface
        self._stats = stats
        self._x, self._y = x, y
        self._w, self._h = width, height
        self._font = pygame.font.SysFont("segoeui", 13)
        self._font_bold = pygame.font.SysFont("segoeui", 13, bold=True)
        self._chart_cache: pygame.Surface | None = None
        self._last_ep = -1

    def draw(self, episode: int, epsilon: float, training: bool) -> None:
        """Repaint the stats panel (status lines + chart)."""
        panel = pygame.Surface((self._w, self._h))
        panel.fill(COLOR_PANEL_BG)

        stats_h = 110
        card = pygame.Rect(4, 0, self._w - 8, stats_h)
        pygame.draw.rect(panel, COLOR_PANEL_SECTION, card, border_radius=6)

        status_text = "● Training" if training else "○ Idle"
        status_color = COLOR_SUCCESS if training else COLOR_TEXT_MUTED
        panel.blit(self._font_bold.render(status_text, True, status_color),
                   (card.x + 10, 6))
        self._kv(panel, "Episode", str(episode), card.x + 10, 28)
        self._kv(panel, "Epsilon", f"{epsilon:.4f}", card.x + 10, 48)

        latest = self._stats.latest()
        if latest:
            self._kv(panel, "Last reward",
                     f"{latest.total_reward:.1f}", card.x + 10, 68)
            self._kv(panel, "Steps", str(latest.steps), card.x + 10, 88)

        chart = self._get_chart()
        chart_y = stats_h + 6
        if chart:
            panel.blit(chart, (0, chart_y))
        else:
            hint = self._font.render("Chart appears after 2+ episodes",
                                     True, COLOR_TEXT_MUTED)
            panel.blit(hint, (14, chart_y + 10))

        self._surface.blit(panel, (self._x, self._y))

    def _kv(self, surface: pygame.Surface, key: str, value: str,
            x: int, y: int) -> None:
        surface.blit(self._font.render(key, True, COLOR_TEXT_MUTED), (x, y))
        val_img = self._font_bold.render(value, True, COLOR_TEXT)
        surface.blit(val_img, (x + 92, y))

    def _get_chart(self) -> pygame.Surface | None:
        ep = self._stats.episode_count
        if ep < 2:
            return None
        if ep == self._last_ep and self._chart_cache:
            return self._chart_cache

        chart_h = max(90, self._h - 120)
        chart_w = self._w
        fig, ax = plt.subplots(figsize=(chart_w / 100, chart_h / 100), dpi=100)
        bg = "#1a1d24"
        fig.patch.set_facecolor(bg)
        ax.set_facecolor(bg)
        ax.plot(self._stats.rewards,
                color=f"#{COLOR_ACCENT[0]:02x}{COLOR_ACCENT[1]:02x}"
                      f"{COLOR_ACCENT[2]:02x}",
                linewidth=1.0)
        ax.set_xlabel("Episode", color="#9ca0ac", fontsize=7)
        ax.set_ylabel("Reward", color="#9ca0ac", fontsize=7)
        ax.tick_params(colors="#9ca0ac", labelsize=6)
        for spine in ax.spines.values():
            spine.set_edgecolor("#3a3f4b")
        ax.grid(True, color="#2a2e38", linewidth=0.5)
        fig.tight_layout(pad=0.4)

        buf = io.BytesIO()
        fig.savefig(buf, format="png", facecolor=fig.get_facecolor())
        plt.close(fig)
        buf.seek(0)
        self._chart_cache = pygame.image.load(buf, "png")
        self._last_ep = ep
        return self._chart_cache
