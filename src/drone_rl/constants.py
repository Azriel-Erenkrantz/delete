"""Immutable project-wide constants: colors, action indices, cell type keys."""

# ── Action indices ───────────────────────────────────────────────────────────
ACTION_UP = 0
ACTION_DOWN = 1
ACTION_LEFT = 2
ACTION_RIGHT = 3
NUM_ACTIONS = 4

# Row/col deltas indexed by action
ACTION_DELTAS: dict[int, tuple[int, int]] = {
    ACTION_UP: (-1, 0),
    ACTION_DOWN: (1, 0),
    ACTION_LEFT: (0, -1),
    ACTION_RIGHT: (0, 1),
}

ACTION_NAMES: dict[int, str] = {
    ACTION_UP: "UP",
    ACTION_DOWN: "DOWN",
    ACTION_LEFT: "LEFT",
    ACTION_RIGHT: "RIGHT",
}

# ── GUI colours (R, G, B) ────────────────────────────────────────────────────
COLOR_EMPTY = (255, 255, 255)
COLOR_START = (50, 205, 50)       # lime green
COLOR_GOAL = (255, 215, 0)        # gold
COLOR_BUILDING = (128, 128, 128)  # gray
COLOR_TRAP = (220, 50, 50)        # red
COLOR_WIND = (173, 216, 230)      # light blue
COLOR_DRONE = (30, 100, 200)      # blue
COLOR_PATH = (255, 165, 0)        # orange
COLOR_GRID_LINE = (200, 200, 200)
COLOR_BACKGROUND = (240, 240, 240)
COLOR_PANEL_BG = (30, 30, 30)
COLOR_TEXT = (255, 255, 255)
COLOR_TEXT_DARK = (20, 20, 20)
COLOR_BUTTON = (70, 130, 180)
COLOR_BUTTON_HOVER = (100, 160, 210)
COLOR_BUTTON_ACTIVE = (50, 100, 150)

# ── Cell type string keys (used in config / serialisation) ───────────────────
CELL_EMPTY = "empty"
CELL_START = "start"
CELL_GOAL = "goal"
CELL_BUILDING = "building"
CELL_TRAP = "trap"
CELL_WIND = "wind"

# ── Misc ─────────────────────────────────────────────────────────────────────
RESULTS_DIR = "results"
CONFIG_PATH = "config/setup.json"
