"""Immutable project-wide constants: colors, action indices, cell type keys."""

# ── Action indices ───────────────────────────────────────────────────────────
ACTION_UP = 0
ACTION_DOWN = 1
ACTION_LEFT = 2
ACTION_RIGHT = 3
NUM_ACTIONS = 4

ACTION_DELTAS: dict[int, tuple[int, int]] = {
    ACTION_UP: (-1, 0),
    ACTION_DOWN: (1, 0),
    ACTION_LEFT: (0, -1),
    ACTION_RIGHT: (0, 1),
}

ACTION_NAMES: dict[int, str] = {
    ACTION_UP: "UP", ACTION_DOWN: "DOWN",
    ACTION_LEFT: "LEFT", ACTION_RIGHT: "RIGHT",
}

# ── GUI palette ──────────────────────────────────────────────────────────────
# Grid area
COLOR_BACKGROUND = (245, 247, 250)
COLOR_GRID_LINE = (215, 220, 228)

# Cell colors (Material-inspired, softer)
COLOR_EMPTY = (255, 255, 255)
COLOR_START = (76, 175, 80)        # green 500
COLOR_GOAL = (255, 193, 7)         # amber 500
COLOR_BUILDING = (96, 125, 139)    # blue-grey 500
COLOR_TRAP = (239, 83, 80)         # red 400
COLOR_WIND = (129, 212, 250)       # light blue 300

# Drone + overlays
COLOR_DRONE = (33, 150, 243)       # blue 500
COLOR_DRONE_RING = (13, 71, 161)   # darker blue outline
COLOR_TRAIL = (100, 181, 246)      # light blue 300
COLOR_PATH = (255, 152, 0)         # orange 500
COLOR_HOVER = (33, 150, 243)       # accent for hover preview (alpha blended)

# Panel
COLOR_PANEL_BG = (26, 29, 36)
COLOR_PANEL_SECTION = (37, 41, 51)
COLOR_PANEL_DIVIDER = (52, 57, 68)

# Text
COLOR_TEXT = (235, 238, 245)
COLOR_TEXT_MUTED = (150, 158, 172)
COLOR_TEXT_DARK = (20, 22, 30)
COLOR_TITLE = (255, 255, 255)

# Buttons
COLOR_BUTTON = (55, 60, 72)
COLOR_BUTTON_HOVER = (72, 78, 94)
COLOR_BUTTON_ACTIVE = (33, 150, 243)
COLOR_BUTTON_DISABLED = (50, 52, 60)
COLOR_ACCENT = (33, 150, 243)
COLOR_SUCCESS = (76, 175, 80)
COLOR_DANGER = (239, 83, 80)

# ── Cell type string keys ────────────────────────────────────────────────────
CELL_EMPTY = "empty"
CELL_START = "start"
CELL_GOAL = "goal"
CELL_BUILDING = "building"
CELL_TRAP = "trap"
CELL_WIND = "wind"

# ── Misc ─────────────────────────────────────────────────────────────────────
RESULTS_DIR = "results"
CONFIG_PATH = "config/setup.json"
