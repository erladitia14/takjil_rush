"""
views/game_over_view.py — End of level screen
"""
import arcade
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, asset


def _star_rating(score: int) -> str:
    if score >= 150:
        return "⭐⭐⭐  Luar Biasa!"
    elif score >= 80:
        return "⭐⭐  Bagus!"
    elif score >= 30:
        return "⭐  Cukup Baik"
    return "💀  Coba Lagi!"


class GameOverView(arcade.View):
    """Displays final score and a replay button."""

    def __init__(self, score: int, win: bool = True):
        super().__init__()
        self.score = score
        self.win = win
        self.background = None
        self.btn_x = SCREEN_WIDTH / 2
        self.btn_y = SCREEN_HEIGHT / 2 - 80
        self.btn_w = 260
        self.btn_h = 60

    def on_show_view(self):
        self.background = arcade.load_texture(asset("bg_counter.png"))

    def on_draw(self):
        self.clear()
        arcade.draw_texture_rect(
            self.background,
            arcade.XYWH(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, SCREEN_WIDTH, SCREEN_HEIGHT)
        )

        # Overlay panel
        arcade.draw_rect_filled(
            arcade.XYWH(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 + 50, 600, 280),
            (20, 10, 50, 220)
        )

        title = "⏰ Waktu Habis!" if self.win else "💔 Game Over!"
        title_color = (255, 220, 80) if self.win else (220, 80, 80)
        arcade.draw_text(title, SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 + 155,
                         title_color, font_size=42, bold=True,
                         anchor_x="center", anchor_y="center")

        arcade.draw_text(f"Skor Akhir: {self.score}",
                         SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 + 100,
                         (255, 255, 255), font_size=26,
                         anchor_x="center", anchor_y="center")

        arcade.draw_text(_star_rating(self.score),
                         SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 + 55,
                         (255, 200, 50), font_size=22,
                         anchor_x="center", anchor_y="center")

        # Replay button
        bx, by = self.btn_x, self.btn_y
        arcade.draw_rect_filled(
            arcade.XYWH(bx, by, self.btn_w, self.btn_h),
            (80, 140, 220)
        )
        arcade.draw_rect_outline(
            arcade.XYWH(bx, by, self.btn_w, self.btn_h),
            (40, 90, 160), border_width=3
        )
        arcade.draw_text("🔄  MAIN LAGI",
                         bx, by, (255, 255, 255), font_size=20, bold=True,
                         anchor_x="center", anchor_y="center")

    def on_mouse_press(self, x, y, button, modifiers):
        bx, by = self.btn_x, self.btn_y
        hw, hh = self.btn_w / 2, self.btn_h / 2
        if bx - hw <= x <= bx + hw and by - hh <= y <= by + hh:
            from views.menu_view import MenuView
            self.window.show_view(MenuView())
