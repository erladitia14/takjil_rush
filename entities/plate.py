"""
entities/plate.py — Plate sprite that holds prepared food items
"""
import os
import arcade
from constants import asset, COLOR_SELECTED, COLOR_WHITE, PLATE_SCALE, FOOD_ICON_SIZE


class Plate(arcade.Sprite):
    """
    A plate-like container that sits on the counter. Can hold up to 8 food items.
    """
    MAX_ITEMS = 8

    def __init__(self, x: float, y: float, scale: float = PLATE_SCALE):
        plate_texture = asset("plate.png")
        if os.path.exists(plate_texture):
            super().__init__(plate_texture, scale=scale)
        else:
            super().__init__()
            # Keep a clickable area when plate art is removed.
            self.width = FOOD_ICON_SIZE * 4 + 28
            self.height = FOOD_ICON_SIZE * 2 + 24
        self.center_x = x
        self.center_y = y

        self.items: list = []   # list of FoodItem
        self.selected: bool = False

    # ------------------------------------------------------------------
    def add_food(self, food_item) -> bool:
        """Add a FoodItem to the plate. Returns True on success."""
        if len(self.items) < self.MAX_ITEMS:
            self.items.append(food_item)
            return True
        return False

    def is_full(self) -> bool:
        return len(self.items) >= self.MAX_ITEMS

    def is_empty(self) -> bool:
        return len(self.items) == 0

    def clear(self):
        self.items.clear()

    def matches_order(self, order: list) -> bool:
        """
        Check if the plate satisfies a customer order (list of food names).
        Order is satisfied if every item in order is present on plate.
        """
        plate_names = [f.name for f in self.items]
        for food_name in order:
            if food_name in plate_names:
                plate_names.remove(food_name)
            else:
                return False
        return True

    # ------------------------------------------------------------------
    def draw_food_icons(self):
        """Draw small food icons stacked on top of the plate."""
        for i, (x, y) in enumerate(self.get_item_positions()):
            texture = arcade.load_texture(self.items[i].texture_cooked)
            arcade.draw_texture_rect(texture, arcade.XYWH(x, y, FOOD_ICON_SIZE, FOOD_ICON_SIZE))

    def get_item_positions(self) -> list[tuple[float, float]]:
        """Return icon positions for each food currently shown on this plate."""
        count = len(self.items)
        if count == 0:
            return []
        icon = FOOD_ICON_SIZE
        spacing = icon + 8
        cols = min(4, count)
        rows = (count + cols - 1) // cols

        total_w = cols * spacing - 8
        total_h = rows * spacing - 8
        start_x = self.center_x - total_w / 2 + icon / 2
        start_y = self.center_y + total_h / 2 - icon / 2

        positions: list[tuple[float, float]] = []
        for i in range(count):
            row = i // cols
            col = i % cols
            x = start_x + col * spacing
            y = start_y - row * spacing
            positions.append((x, y))
        return positions

    def contains_point(self, x: float, y: float) -> bool:
        """Check click hit for icon area or fallback plate area."""
        half_icon = FOOD_ICON_SIZE / 2
        for ix, iy in self.get_item_positions():
            if abs(x - ix) <= half_icon and abs(y - iy) <= half_icon:
                return True
        return abs(x - self.center_x) <= self.width / 2 and abs(y - self.center_y) <= self.height / 2

    def get_nearest_item_index(self, x: float, y: float):
        """Get index of the icon nearest to the click point."""
        if self.is_empty():
            return None
        positions = self.get_item_positions()
        if not positions:
            return None
        nearest_index = 0
        nearest_dist = float("inf")
        for i, (ix, iy) in enumerate(positions):
            dist = (x - ix) ** 2 + (y - iy) ** 2
            if dist < nearest_dist:
                nearest_dist = dist
                nearest_index = i
        return nearest_index

    def get_item(self, index: int):
        """Get item by index safely."""
        if 0 <= index < len(self.items):
            return self.items[index]
        return None

    def get_item_texture(self, index: int):
        """Get cooked texture for an item index."""
        food = self.get_item(index)
        if food is None:
            return None
        return arcade.load_texture(food.texture_cooked)

    def remove_item(self, index: int):
        """Remove and return one item by index."""
        if 0 <= index < len(self.items):
            return self.items.pop(index)
        return None

    def get_drag_textures(self) -> list:
        """Return list of arcade.Texture for items on this plate (for drag visual)."""
        textures = []
        for food in self.items:
            textures.append(arcade.load_texture(food.texture_cooked))
        return textures

    def draw_selection_highlight(self):
        if self.selected:
            arcade.draw_rect_outline(
                arcade.XYWH(self.center_x, self.center_y, self.width + 8, self.height + 8),
                COLOR_SELECTED[:3],
                border_width=4
            )
