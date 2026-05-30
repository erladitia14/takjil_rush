"""
views/game_view.py — The main gameplay loop (Arcade 3.x compatible)
Supports drag & drop food delivery to customers.
"""
import arcade

from constants import (
    SCREEN_WIDTH, SCREEN_HEIGHT,
    LEVEL_DURATION, PLAYER_MAX_LIVES, SCORE_PER_SERVE,
    STATION_FRYER_RECT, STATION_KOLAK_RECT, STATION_DISPENSER_RECT,
    PLATE_POS, PLATE_SCALE,
    ESBUAH_SLOT_POS, ESBUAH_SLOT_SIZE,
    asset,
    COLOR_BAR_BG, COLOR_BAR_GREEN, COLOR_BAR_YELLOW, COLOR_BAR_RED,
    COLOR_SELECTED,
    FOOD_GORENGAN, FOOD_KOLAK,
    FOOD_ICON_SIZE,
)
from entities.food_item import GORENGAN, KOLAK, ESBUAH
from entities.station import Station, StationState
from entities.plate import Plate
from entities.food_slot import FoodSlot
from managers.customer_manager import CustomerManager
from managers.ui_manager import UIManager


class GameView(arcade.View):
    """Main game view: serving customers with takjil."""

    def __init__(self):
        super().__init__()
        self.background = None

        self.station_list: arcade.SpriteList = None
        self.plate_list:   arcade.SpriteList = None
        self.customer_list: arcade.SpriteList = None

        self.stations: list[Station] = []

        # 1 piring (gorengan + kolak)
        self.plate: Plate = None
        # 1 slot langsung (es buah, tanpa gambar piring)
        self.esbuah_slot: FoodSlot = None

        self.customer_manager: CustomerManager = None
        self.ui_manager: UIManager = None

        # Objek yang sedang dipilih player (bisa Plate atau FoodSlot)
        self.selected: object = None

        # --- Drag & Drop state (per-item) ---
        self.drag_source: object = None       # Plate or FoodSlot source
        self.drag_item_index: int = -1        # index of item being dragged
        self.drag_item: object = None         # FoodItem currently dragged
        self.drag_texture = None              # single texture shown while dragging
        self.drag_mouse_x: float = 0.0        # current mouse x during drag
        self.drag_mouse_y: float = 0.0        # current mouse y during drag
        self.drag_threshold: float = 5.0      # pixels moved before drag starts
        self.drag_started: bool = False        # True once mouse moves past threshold
        self.drag_origin_x: float = 0.0       # mouse press origin x
        self.drag_origin_y: float = 0.0       # mouse press origin y

        self.score:     int   = 0
        self.lives:     int   = PLAYER_MAX_LIVES
        self.time_left: float = LEVEL_DURATION

    # ------------------------------------------------------------------
    def on_show_view(self):
        arcade.set_background_color(arcade.color.BLACK)
        self.background = arcade.load_texture(asset("bg_counter.png"))

        self.station_list  = arcade.SpriteList()
        self.plate_list    = arcade.SpriteList()
        self.customer_list = arcade.SpriteList()

        # --- Stations ---
        fx, fy, fw, fh = STATION_FRYER_RECT
        kx, ky, kw, kh = STATION_KOLAK_RECT
        dx, dy, dw, dh = STATION_DISPENSER_RECT

        fryer     = Station(GORENGAN, asset("station_fryer.png"),     fx, fy, scale=fw / 256)
        kolak     = Station(KOLAK,    asset("station_kolak.png"),     kx, ky, scale=kw / 256)
        dispenser = Station(ESBUAH,   asset("station_dispenser.png"), dx, dy, scale=dw / 256)
        self.stations = [fryer, kolak, dispenser]
        for s in self.stations:
            self.station_list.append(s)

        # --- 1 Plate (untuk Gorengan & Kolak) ---
        px, py = PLATE_POS
        self.plate = Plate(px, py, scale=PLATE_SCALE)
        self.plate_list.append(self.plate)

        # --- Es Buah Slot (tanpa gambar piring) ---
        ex, ey = ESBUAH_SLOT_POS
        self.esbuah_slot = FoodSlot(ex, ey, size=ESBUAH_SLOT_SIZE)

        # --- Managers ---
        self.customer_manager = CustomerManager()
        self.ui_manager       = UIManager()

        self.customer_manager.spawn_customer()
        self._sync_customer_list()

    # ------------------------------------------------------------------
    def on_draw(self):
        self.clear()

        # Background
        arcade.draw_texture_rect(
            self.background,
            arcade.XYWH(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, SCREEN_WIDTH, SCREEN_HEIGHT)
        )

        # Stations (sprite + lingkaran progres + label)
        self.station_list.draw()
        for station in self.stations:
            station.draw_progress_circle()
            station.draw_state_label()

        # Main food area (icons only, plate visual removed)
        self.plate.draw_food_icons()

        # Es Buah Slot (ikon langsung, tanpa piring)
        self.esbuah_slot.draw()

        # Customers
        self._sync_customer_list()
        self.customer_list.draw()
        for customer in self.customer_manager.active_customers:
            customer.draw_order_bubble()
            customer.draw_patience_bar()

        # HUD (always on top)
        self.ui_manager.draw(self.score, self.time_left, self.lives)

        # --- Draw drag visual (food icons following cursor) ---
        if self.drag_source is not None and self.drag_started and self.drag_texture is not None:
            self._draw_drag_visual()

        # Game-over overlay
        if self.lives <= 0:
            self._draw_overlay("💔 Semua pelanggan kecewa!", (220, 60, 60))

    # ------------------------------------------------------------------
    def _draw_drag_visual(self):
        """Draw one food icon at cursor while dragging."""
        icon = FOOD_ICON_SIZE
        arcade.draw_circle_filled(
            self.drag_mouse_x,
            self.drag_mouse_y,
            icon * 0.9,
            (255, 255, 200, 100),
        )
        arcade.draw_texture_rect(
            self.drag_texture,
            arcade.XYWH(self.drag_mouse_x, self.drag_mouse_y, icon, icon)
        )

    # ------------------------------------------------------------------
    def on_update(self, delta_time: float):
        if self.lives <= 0:
            return

        self.time_left -= delta_time
        if self.time_left <= 0:
            self.time_left = 0
            self._end_level(win=True)
            return

        for station in self.stations:
            station.update(delta_time)

        departed = self.customer_manager.update(delta_time)
        self._sync_customer_list()

        for c in departed:
            if not c.served:
                self.lives -= 1
                if self.lives <= 0:
                    self._end_level(win=False)
                    return

    # ------------------------------------------------------------------
    def on_mouse_press(self, x: float, y: float, button: int, modifiers: int):
        if self.lives <= 0:
            from views.menu_view import MenuView
            self.window.show_view(MenuView())
            return
        if button != arcade.MOUSE_BUTTON_LEFT:
            return

        # 1) Station clicks (tetap klik biasa, bukan drag)
        for station in self.stations:
            if self._hit(x, y, station.center_x, station.center_y,
                         station.width, station.height):
                self._handle_station_click(station)
                return

        # 2) Plate — mulai drag jika ada makanan
        if self.plate.contains_point(x, y):
            if not self.plate.is_empty():
                index = self.plate.get_nearest_item_index(x, y)
                if index is not None:
                    self._start_drag(self.plate, index, x, y)
            return

        # 3) Es Buah Slot — mulai drag jika ada makanan
        if self.esbuah_slot.contains_point(x, y):
            if not self.esbuah_slot.is_empty():
                index = self.esbuah_slot.get_nearest_item_index(x, y)
                if index is not None:
                    self._start_drag(self.esbuah_slot, index, x, y)
            return

        # 4) Klik area kosong → batalkan seleksi
        self._deselect()

    # ------------------------------------------------------------------
    def on_mouse_motion(self, x: float, y: float, dx: float, dy: float):
        """Track mouse motion for drag detection."""
        if self.drag_source is not None:
            self.drag_mouse_x = x
            self.drag_mouse_y = y

            # Activate drag visual once mouse moves past threshold
            if not self.drag_started:
                dist = ((x - self.drag_origin_x) ** 2 + (y - self.drag_origin_y) ** 2) ** 0.5
                if dist >= self.drag_threshold:
                    self.drag_started = True

    # ------------------------------------------------------------------
    def on_mouse_release(self, x: float, y: float, button: int, modifiers: int):
        if button != arcade.MOUSE_BUTTON_LEFT:
            return

        if self.drag_source is None:
            return

        source = self.drag_source
        item_index = self.drag_item_index

        if self.drag_started:
            # Cek apakah di-drop di atas customer
            drop_handled = False
            for customer in self.customer_manager.active_customers:
                if self._hit(x, y, customer.center_x, customer.center_y,
                             customer.width, customer.height):
                    self._handle_serve_drag(customer, source, item_index)
                    drop_handled = True
                    break

            # Jika tidak di-drop ke customer valid → snap back (tidak ada perubahan)
            if not drop_handled:
                pass  # makanan tetap di tempatnya
        else:
            # Klik tanpa drag → toggle select (perilaku lama)
            if isinstance(source, Plate):
                self._handle_plate_click()
            elif isinstance(source, FoodSlot):
                self._handle_esbuah_click()

        # Reset drag state
        self._end_drag()

    # ------------------------------------------------------------------
    def _start_drag(self, source, item_index: int, x: float, y: float):
        """Begin a potential drag operation."""
        self._deselect()
        self.drag_source = source
        self.drag_item_index = item_index
        self.drag_item = source.get_item(item_index)
        self.drag_texture = source.get_item_texture(item_index)
        self.drag_origin_x = x
        self.drag_origin_y = y
        self.drag_mouse_x = x
        self.drag_mouse_y = y
        self.drag_started = False

    def _end_drag(self):
        """Reset all drag state."""
        self.drag_source = None
        self.drag_item_index = -1
        self.drag_item = None
        self.drag_texture = None
        self.drag_started = False

    # ------------------------------------------------------------------
    def _handle_serve_drag(self, customer, source, item_index: int):
        """Serve food to customer via drag & drop."""
        if source is None:
            return
        dragged_item = source.get_item(item_index)
        if dragged_item is None:
            return
        if not customer.accept_item(dragged_item.name):
            return
        source.remove_item(item_index)
        if customer.served:
            self.score += SCORE_PER_SERVE
            self.customer_manager.remove_customer(customer)
            self._sync_customer_list()

    # ------------------------------------------------------------------
    def _handle_station_click(self, station: Station):
        """Klik station masak."""
        if station.food_type.is_instant:
            # Es Buah → langsung ke slot esbuah
            if not self.esbuah_slot.is_full():
                self.esbuah_slot.add_food(station.food_type)
            return

        if station.state == StationState.IDLE:
            station.start_cooking()

        elif station.state == StationState.DONE:
            # Ambil makanan → taruh di plate (jika ada ruang)
            if not self.plate.is_full():
                food = station.collect_food()
                self.plate.add_food(food)

        elif station.state == StationState.BURNT:
            station.state   = StationState.IDLE
            station.elapsed = 0.0

    def _handle_plate_click(self):
        """Toggle seleksi piring."""
        if self.selected is self.plate:
            self._deselect()
        else:
            self._deselect()
            self.plate.selected = True
            self.selected = self.plate

    def _handle_esbuah_click(self):
        """Toggle seleksi slot Es Buah."""
        if self.selected is self.esbuah_slot:
            self._deselect()
        else:
            self._deselect()
            self.esbuah_slot.selected = True
            self.selected = self.esbuah_slot

    def _handle_serve(self, customer):
        """Sajikan makanan ke pelanggan dari objek yang dipilih (click mode)."""
        obj = self.selected
        if obj is None:
            return

        # Ambil isi objek yang dipilih
        if isinstance(obj, Plate):
            if obj.is_empty():
                return
            matches = obj.matches_order(customer.order)
            if matches:
                self.score += SCORE_PER_SERVE
                obj.clear()
                self._deselect()
                self.customer_manager.remove_customer(customer)
                self._sync_customer_list()
            else:
                self._deselect()

        elif isinstance(obj, FoodSlot):
            if obj.is_empty():
                return
            matches = obj.matches_order(customer.order)
            if matches:
                self.score += SCORE_PER_SERVE
                obj.clear()
                self._deselect()
                self.customer_manager.remove_customer(customer)
                self._sync_customer_list()
            else:
                self._deselect()

    def _deselect(self):
        if self.selected is self.plate:
            self.plate.selected = False
        elif self.selected is self.esbuah_slot:
            self.esbuah_slot.selected = False
        self.selected = None

    # ------------------------------------------------------------------
    def _sync_customer_list(self):
        self.customer_list.clear()
        for c in self.customer_manager.active_customers:
            self.customer_list.append(c)

    @staticmethod
    def _hit(mx, my, cx, cy, w, h) -> bool:
        return abs(mx - cx) <= w / 2 and abs(my - cy) <= h / 2

    def _draw_overlay(self, text: str, color):
        arcade.draw_rect_filled(
            arcade.XYWH(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, SCREEN_WIDTH, SCREEN_HEIGHT),
            (0, 0, 0, 160)
        )
        arcade.draw_text(
            text,
            SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 + 30,
            color, font_size=40, bold=True,
            anchor_x="center", anchor_y="center"
        )
        arcade.draw_text(
            "Klik di mana saja untuk kembali ke menu",
            SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 - 30,
            (220, 220, 220), font_size=18,
            anchor_x="center", anchor_y="center"
        )

    def _end_level(self, win: bool):
        from views.game_over_view import GameOverView
        self.window.show_view(GameOverView(self.score, win=win))
