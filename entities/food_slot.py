"""
entities/food_slot.py - FoodSlot replaces Plate for direct food icons.
"""
import arcade
from constants import FOOD_ICON_SIZE, COLOR_SELECTED

try:
    from constants import FOOD_SLOT_SIZE
except ImportError:
    FOOD_SLOT_SIZE = 48


class FoodSlot:
    """
    Invisible slot on the counter that can hold up to 8 food items.
    Items are drawn directly as icons.
    """

    MAX_ITEMS = 8

    def __init__(self, x: float, y: float, size: int = None):
        self.center_x = x
        self.center_y = y
        self.items: list = []
        self.selected: bool = False
        self.slot_size = size if size is not None else FOOD_SLOT_SIZE
        self.icon_size = FOOD_ICON_SIZE

    # ------------------------------------------------------------------
    def add_food(self, food_item) -> bool:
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
        slot_names = [f.name for f in self.items]
        for food_name in order:
            if food_name in slot_names:
                slot_names.remove(food_name)
            else:
                return False
        return True

    def get_item_positions(self) -> list[tuple[float, float]]:
        """Return icon positions for each food currently shown in this slot."""
        if not self.items:
            return []
        count = len(self.items)
        icon = self.icon_size
        spacing = icon + 8
        cols = min(4, count)
        rows = (count + cols - 1) // cols

        total_w = cols * spacing - 8
        total_h = rows * spacing - 8
        start_x = self.center_x - total_w / 2 + icon / 2
        start_y = self.center_y + total_h / 2 - icon / 2

        positions = []
        for i in range(count):
            row = i // cols
            col = i % cols
            positions.append((start_x + col * spacing, start_y - row * spacing))
        return positions

    def get_nearest_item_index(self, x: float, y: float):
        """Get index of the icon nearest to the click point."""
        if self.is_empty():
            return None
        positions = self.get_item_positions()
        nearest_index = 0
        nearest_dist = float("inf")
        for i, (ix, iy) in enumerate(positions):
            dist = (x - ix) ** 2 + (y - iy) ** 2
            if dist < nearest_dist:
                nearest_dist = dist
                nearest_index = i
        return nearest_index

    def get_item(self, index: int):
        if 0 <= index < len(self.items):
            return self.items[index]
        return None

    def get_item_texture(self, index: int):
        food = self.get_item(index)
        if food is None:
            return None
        return arcade.load_texture(food.texture_cooked)

    def remove_item(self, index: int):
        if 0 <= index < len(self.items):
            return self.items.pop(index)
        return None

    def get_drag_textures(self) -> list:
        textures = []
        for food in self.items:
            textures.append(arcade.load_texture(food.texture_cooked))
        return textures

    def contains_point(self, x: float, y: float) -> bool:
        half_icon = self.icon_size / 2
        for ix, iy in self.get_item_positions():
            if abs(x - ix) <= half_icon and abs(y - iy) <= half_icon:
                return True
        half = self.slot_size / 2
        return abs(x - self.center_x) <= half and abs(y - self.center_y) <= half

    # ------------------------------------------------------------------
    def draw(self):
        self._draw_slot_bg()
        self._draw_food_icons()

    def _draw_slot_bg(self):
        radius = self.slot_size / 2
        color = COLOR_SELECTED[:3] if self.selected else (100, 100, 100, 120)
        arcade.draw_circle_outline(
            self.center_x,
            self.center_y,
            radius,
            color,
            border_width=2 if self.selected else 1,
        )

    def _draw_food_icons(self):
        for i, (tx, ty) in enumerate(self.get_item_positions()):
            texture = arcade.load_texture(self.items[i].texture_cooked)
            arcade.draw_texture_rect(texture, arcade.XYWH(tx, ty, self.icon_size, self.icon_size))
