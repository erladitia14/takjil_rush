"""
entities/food_item.py — FoodItem data class
"""
from dataclasses import dataclass
from constants import (
    FOOD_GORENGAN, FOOD_KOLAK, FOOD_ESBUAH,
    COOK_TIME_GORENGAN, BURN_TIME_GORENGAN,
    COOK_TIME_KOLAK, BURN_TIME_KOLAK,
    asset
)


@dataclass
class FoodItem:
    """Represents a single food type in the game."""
    name: str
    texture_raw: str          # path to raw asset (or None)
    texture_cooked: str       # path to cooked asset
    texture_burnt: str        # path to burnt asset (or None)
    cook_time: float          # seconds to cook (0 = instant)
    burn_time: float          # seconds after done before burnt (0 = never)
    is_instant: bool = False  # True for Es Buah (no station needed)


# --- Predefined food instances ---
GORENGAN = FoodItem(
    name=FOOD_GORENGAN,
    texture_raw=asset("gorengan.png"),
    texture_cooked=asset("gorengan.png"),
    texture_burnt=asset("gorengan.png"),
    cook_time=COOK_TIME_GORENGAN,
    burn_time=BURN_TIME_GORENGAN,
    is_instant=False,
)

KOLAK = FoodItem(
    name=FOOD_KOLAK,
    texture_raw=None,
    texture_cooked=asset("food_kolak.png"),
    texture_burnt=None,
    cook_time=COOK_TIME_KOLAK,
    burn_time=BURN_TIME_KOLAK,
    is_instant=False,
)

ESBUAH = FoodItem(
    name=FOOD_ESBUAH,
    texture_raw=None,
    texture_cooked=asset("food_esbuah.png"),
    texture_burnt=None,
    cook_time=0.0,
    burn_time=0.0,
    is_instant=True,
)

ALL_FOODS = [GORENGAN, KOLAK, ESBUAH]
FOOD_MAP = {f.name: f for f in ALL_FOODS}
