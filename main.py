"""
main.py — Entry point for Takjil Rush
Run: python main.py  (from inside the takjil_rush/ directory)
"""
import sys
import os

# Ensure the project root is on sys.path so all imports work correctly
sys.path.insert(0, os.path.dirname(__file__))

import arcade
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE
from views.menu_view import MenuView


def main():
    window = arcade.Window(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE, resizable=False)
    menu = MenuView()
    window.show_view(menu)
    arcade.run()


if __name__ == "__main__":
    main()
