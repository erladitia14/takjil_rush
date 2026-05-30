"""
views/menu_view.py — Main Menu screen
"""
import arcade
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, asset


class MenuView(arcade.View):
    """Displays the main menu with Start button."""

    def __init__(self):
        super().__init__()
        self.background = None
        # Button bounds
        self.btn_x = SCREEN_WIDTH / 2
        self.btn_y = SCREEN_HEIGHT / 2 - 60
        self.btn_w = 240
        self.btn_h = 60

    def on_show_view(self):
        self.background = arcade.load_texture(asset("bg_counter.png"))

    def on_draw(self):
        self.clear()

        # Background
        arcade.draw_texture_rect(
            self.background,
            arcade.XYWH(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, SCREEN_WIDTH, SCREEN_HEIGHT)
        )

        # Title panel
        arcade.draw_rect_filled(
            arcade.XYWH(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 + 120, 700, 140),
            (20, 10, 50, 210)
        )
        arcade.draw_text(
            "🌙 TAKJIL RUSH",
            SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 + 155,
            (255, 220, 80),
            font_size=52,
            bold=True,
            anchor_x="center",
            anchor_y="center",
        )
        arcade.draw_text(
            "Berbagi Takjil di Bulan Ramadhan",
            SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 + 105,
            (230, 200, 255),
            font_size=18,
            anchor_x="center",
            anchor_y="center",
        )

        # Start button
        bx, by = self.btn_x, self.btn_y
        arcade.draw_rect_filled(
            arcade.XYWH(bx, by, self.btn_w, self.btn_h),
            (60, 180, 100)
        )
        arcade.draw_rect_outline(
            arcade.XYWH(bx, by, self.btn_w, self.btn_h),
            (30, 120, 60),
            border_width=3
        )
        arcade.draw_text(
            "▶  MULAI",
            bx, by,
            (255, 255, 255),
            font_size=22,
            bold=True,
            anchor_x="center",
            anchor_y="center",
        )

        # How to play hint
        arcade.draw_text(
            "Klik station untuk memasak • Klik piring lalu pelanggan untuk melayani",
            SCREEN_WIDTH / 2, 36,
            (200, 200, 200),
            font_size=14,
            anchor_x="center",
        )

    def on_mouse_press(self, x, y, button, modifiers):
        bx, by = self.btn_x, self.btn_y
        hw, hh = self.btn_w / 2, self.btn_h / 2
        if bx - hw <= x <= bx + hw and by - hh <= y <= by + hh:
            from views.game_view import GameView
            self.window.show_view(GameView())
