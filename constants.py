"""
constants.py — Game-wide constants for Takjil Rush
"""
import os
from layout import (
    LAYOUT_STATION_FRYER, LAYOUT_STATION_KOLAK, LAYOUT_STATION_DISPENSER,
    LAYOUT_PLATE, LAYOUT_ESBUAH_SLOT,
    LAYOUT_FOOD_SLOTS, LAYOUT_PLATES, LAYOUT_CUSTOMERS,
    FOOD_SLOT_SIZE, PLATE_SCALE, CUSTOMER_SCALE,
    FOOD_ICON_SIZE, ORDER_ICON_SIZE,
)

# --- Screen ---
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
SCREEN_TITLE = "Takjil Rush 🌙"

# --- Asset Path ---
ASSETS_DIR = os.path.join(os.path.dirname(__file__), "assets")

def asset(filename: str) -> str:
    return os.path.join(ASSETS_DIR, filename)

# --- Colors ---
COLOR_HUD_BG      = (30, 20, 60, 200)
COLOR_BAR_BG      = (80, 80, 80)
COLOR_BAR_GREEN   = (80, 220, 100)
COLOR_BAR_YELLOW  = (230, 210, 50)
COLOR_BAR_RED     = (220, 60, 60)
COLOR_WHITE       = (255, 255, 255)
COLOR_BLACK       = (0, 0, 0)
COLOR_GOLD        = (255, 210, 50)
COLOR_SELECTED    = (255, 255, 100, 180)

# --- Gameplay ---
LEVEL_DURATION          = 180.0   # seconds per level
CUSTOMER_MAX_PATIENCE   = 45.0    # seconds before customer leaves
CUSTOMER_SPAWN_INTERVAL = 8.0     # seconds between spawns
MAX_ACTIVE_CUSTOMERS    = 2
PLAYER_MAX_LIVES        = 3
SCORE_PER_SERVE         = 10

# --- Cooking Times (seconds) ---
COOK_TIME_GORENGAN = 5.0
BURN_TIME_GORENGAN = 14.0
COOK_TIME_KOLAK    = 8.0
BURN_TIME_KOLAK    = 20.0

# --- Station Layout (sourced from layout.py) ---
STATION_FRYER_RECT     = (LAYOUT_STATION_FRYER["x"],     LAYOUT_STATION_FRYER["y"],     LAYOUT_STATION_FRYER["width"],     LAYOUT_STATION_FRYER["height"])
STATION_KOLAK_RECT     = (LAYOUT_STATION_KOLAK["x"],     LAYOUT_STATION_KOLAK["y"],     LAYOUT_STATION_KOLAK["width"],     LAYOUT_STATION_KOLAK["height"])
STATION_DISPENSER_RECT = (LAYOUT_STATION_DISPENSER["x"], LAYOUT_STATION_DISPENSER["y"], LAYOUT_STATION_DISPENSER["width"], LAYOUT_STATION_DISPENSER["height"])

# --- Plate (1 piring untuk Gorengan & Kolak) ---
PLATE_POS   = (LAYOUT_PLATE["x"], LAYOUT_PLATE["y"])
PLATE_SCALE = LAYOUT_PLATE["scale"]

# --- Es Buah Slot (tanpa piring) ---
ESBUAH_SLOT_POS  = (LAYOUT_ESBUAH_SLOT["x"], LAYOUT_ESBUAH_SLOT["y"])
ESBUAH_SLOT_SIZE = LAYOUT_ESBUAH_SLOT["size"]

# Alias kompatibilitas
FOOD_SLOTS   = LAYOUT_FOOD_SLOTS
PLATE_SLOTS  = LAYOUT_FOOD_SLOTS

# --- Customer Queue Positions (sourced from layout.py) ---
CUSTOMER_POSITIONS = LAYOUT_CUSTOMERS

# --- Food names ---
FOOD_GORENGAN = "Gorengan"
FOOD_KOLAK    = "Kolak"
FOOD_ESBUAH   = "Es Buah"
