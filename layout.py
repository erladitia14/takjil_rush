"""
layout.py — Konfigurasi Ukuran & Posisi Semua Elemen Visual

Edit file ini untuk mengatur:
- Ukuran & posisi Station (dapur: Fryer, Kolak, Es Buah)
- Posisi & skala Piring (Plate)
- Posisi Pelanggan (Customer)
- Ukuran ikon Makanan di atas piring

Format STATION     : (center_x, center_y, lebar, tinggi)
Format PLATE/CUSTOMER : (center_x, center_y, skala)
"""

# =============================================================================
#  STATIONS (Meja Memasak)
#  Format: (center_x, center_y, lebar_sprite, tinggi_sprite)
#  Ubah center_x / center_y untuk memindah posisi.
#  Ubah lebar/tinggi untuk memperbesar/perkecil (keduanya sebaiknya sama).
# =============================================================================

LAYOUT_STATION_FRYER = dict(
    x      = 1070,    # posisi horizontal (dari kiri layar)
    y      = 210,    # posisi vertikal   (dari bawah layar)
    width  = 60,    # lebar sprite dalam piksel
    height = 60,    # tinggi sprite dalam piksel
)

LAYOUT_STATION_KOLAK = dict(
    x      = 300,
    y      = 210,
    width  = 50,
    height = 50,
)

LAYOUT_STATION_DISPENSER = dict(
    x      = 980,
    y      = 390,
    width  = 60,
    height = 60,
)


# =============================================================================
#  PLATE (Piring — untuk Gorengan & Kolak)
#  Satu piring dengan gambar plate.png untuk menampung gorengan & kolak.
#  Ubah x/y untuk memindahkan posisi piring.
#  Ubah scale untuk memperbesar atau memperkecil sprite piring.
# =============================================================================

LAYOUT_PLATE = dict(
    x     = 600,   # posisi horizontal piring (dari kiri layar)
    y     = 180,   # posisi vertikal  piring (dari bawah layar)
    scale = 0.20,  # skala sprite (0.1 = kecil, 1.0 = ukuran asli)
)


# =============================================================================
#  ES BUAH SLOT (Tanpa piring — ikon langsung muncul di koordinat ini)
#  Es Buah tidak butuh piring, jadi hanya ditampilkan sebagai ikon.
#  Ubah x/y untuk memindahkan posisi ikon Es Buah.
#  Ubah size untuk memperbesar area klik & ikon.
# =============================================================================

LAYOUT_ESBUAH_SLOT = dict(
    x    = 800,   # posisi horizontal slot Es Buah
    y    = 350,   # posisi vertikal  slot Es Buah
    size = 48,    # ukuran area klik & ikon (piksel)
)

# Alias kompatibilitas (tidak digunakan di kode baru)
LAYOUT_FOOD_SLOTS = [(LAYOUT_PLATE["x"], LAYOUT_PLATE["y"])]
LAYOUT_PLATES     = LAYOUT_FOOD_SLOTS
PLATE_SCALE       = LAYOUT_PLATE["scale"]
FOOD_SLOT_SIZE    = LAYOUT_ESBUAH_SLOT["size"]


# =============================================================================
#  CUSTOMERS (Pelanggan)
#  Jumlah slot harus sama dengan MAX_ACTIVE_CUSTOMERS di constants.py.
#  Format setiap slot: (center_x, center_y)
#  Skala semua pelanggan diatur oleh CUSTOMER_SCALE di bawah.
# =============================================================================

LAYOUT_CUSTOMERS = [
    (440, 400),  # Slot pelanggan 1 (kiri)
    (650, 400),  # Slot pelanggan 2 (kanan)
]

CUSTOMER_SCALE = 0.4  # 1.0 = ukuran asli gambar


# =============================================================================
#  FOOD ICONS (Ikon makanan di atas piring & di balon order pelanggan)
# =============================================================================

FOOD_ICON_SIZE = 100     # ukuran ikon makanan (piksel) di atas piring
ORDER_ICON_SIZE = 50    # ukuran ikon di balon percakapan pelanggan
