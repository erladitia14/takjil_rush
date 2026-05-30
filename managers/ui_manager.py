"""
managers/ui_manager.py — Renders the persistent HUD overlay
"""
import arcade
from constants import (
    SCREEN_WIDTH, SCREEN_HEIGHT,
    COLOR_HUD_BG, COLOR_WHITE, COLOR_GOLD,
    PLAYER_MAX_LIVES, LEVEL_DURATION
)


class UIManager:
    """Draws the HUD: score, timer, lives."""

    def draw(self, score: int, time_left: float, lives: int):
        self._draw_hud_bar()
        self._draw_score(score)
        self._draw_timer(time_left)
        self._draw_lives(lives)

    # ------------------------------------------------------------------
    def _draw_hud_bar(self):
        arcade.draw_rect_filled(
            arcade.XYWH(SCREEN_WIDTH / 2, SCREEN_HEIGHT - 24, SCREEN_WIDTH, 48),
            COLOR_HUD_BG
        )

    def _draw_score(self, score: int):
        arcade.draw_text(
            f"🪙 {score}",
            20, SCREEN_HEIGHT - 20,
            COLOR_GOLD,
            font_size=20,
            bold=True,
            anchor_y="top",
        )

    def _draw_timer(self, time_left: float):
        minutes = int(time_left) // 60
        seconds = int(time_left) % 60
        color = COLOR_WHITE if time_left > 30 else (220, 60, 60)
        arcade.draw_text(
            f"⏱ {minutes:01d}:{seconds:02d}",
            SCREEN_WIDTH / 2, SCREEN_HEIGHT - 20,
            color,
            font_size=22,
            bold=True,
            anchor_x="center",
            anchor_y="top",
        )

    def _draw_lives(self, lives: int):
        hearts = "❤️ " * lives + "🖤 " * (PLAYER_MAX_LIVES - lives)
        arcade.draw_text(
            hearts.strip(),
            SCREEN_WIDTH - 20, SCREEN_HEIGHT - 20,
            (220, 60, 60),
            font_size=18,
            anchor_x="right",
            anchor_y="top",
        )
