"""StatsPanel — live reward/epsilon graph rendered onto a pygame surface."""

from __future__ import annotations

import io

import matplotlib
import pygame

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from drone_rl.constants import COLOR_PANEL_BG, COLOR_TEXT
from drone_rl.shared.stats_collector import StatsCollector


class StatsPanel:
    """Render training stats as a matplotlib chart onto a pygame surface."""

    def __init__(
        self,
        surface: pygame.Surface,
        stats: StatsCollector,
        x: int,
        y: int,
        width: int,
        height: int,
    ) -> None:
        """Bind panel to surface region starting at *(x, y)*."""
        self._surface = surface
        self._stats = stats
        self._x, self._y = x, y
        self._w, self._h = width, height
        self._font_small = pygame.font.SysFont("segoeui", 13)
        self._chart_cache: pygame.Surface | None = None
        self._last_ep = -1

    # ── Public ────────────────────────────────────────────────────────────────

    def draw(self, episode: int, epsilon: float, training: bool) -> None:
        """Repaint the stats panel (text + chart)."""
        panel = pygame.Surface((self._w, self._h))
        panel.fill(COLOR_PANEL_BG)

        status = "Training..." if training else "Idle"
        self._draw_text(panel, f"Status: {status}", 10, 8)
        self._draw_text(panel, f"Episode: {episode}", 10, 30)
        self._draw_text(panel, f"ε = {epsilon:.4f}", 10, 52)

        latest = self._stats.latest()
        if latest:
            self._draw_text(
                panel, f"Last reward: {latest.total_reward:.1f}", 10, 74
            )
            self._draw_text(panel, f"Steps: {latest.steps}", 10, 96)

        chart = self._get_chart()
        if chart:
            panel.blit(chart, (0, 124))
        else:
            hint = self._font_small.render(
                "Graph appears after training", True, (120, 120, 120)
            )
            panel.blit(hint, (10, 140))

        self._surface.blit(panel, (self._x, self._y))

    # ── Internal ──────────────────────────────────────────────────────────────

    def _draw_text(
        self, surface: pygame.Surface, text: str, x: int, y: int
    ) -> None:
        img = self._font_small.render(text, True, COLOR_TEXT)
        surface.blit(img, (x, y))

    def _get_chart(self) -> pygame.Surface | None:
        """Build or return cached matplotlib chart as a pygame Surface."""
        ep = self._stats.episode_count
        if ep < 2:
            return None
        if ep == self._last_ep and self._chart_cache:
            return self._chart_cache

        rewards = self._stats.rewards
        chart_h = max(100, self._h - 130)
        fig, ax = plt.subplots(figsize=(self._w / 100, chart_h / 100), dpi=100)
        fig.patch.set_facecolor("#1e1e1e")
        ax.set_facecolor("#1e1e1e")
        ax.plot(rewards, color="#4fa3e0", linewidth=0.8)
        ax.set_xlabel("Episode", color="white", fontsize=7)
        ax.set_ylabel("Reward", color="white", fontsize=7)
        ax.tick_params(colors="white", labelsize=6)
        for spine in ax.spines.values():
            spine.set_edgecolor("#555555")
        fig.tight_layout(pad=0.5)

        buf = io.BytesIO()
        fig.savefig(buf, format="png", facecolor=fig.get_facecolor())
        plt.close(fig)
        buf.seek(0)
        self._chart_cache = pygame.image.load(buf, "png")
        self._last_ep = ep
        return self._chart_cache
