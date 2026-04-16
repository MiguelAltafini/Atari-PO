# constants.py

# --- Screen Dimensions ---
BLOCK_SIZE = 30
GRID_WIDTH = 10
GRID_HEIGHT = 20

# The right sidebar width for UI
SIDEBAR_WIDTH = 250

SCREEN_WIDTH = (GRID_WIDTH * BLOCK_SIZE) + SIDEBAR_WIDTH
SCREEN_HEIGHT = GRID_HEIGHT * BLOCK_SIZE

# --- Performance ---
FPS = 60

# --- Colors (RGB) ---
# Absolute Black and Grid
BLACK = (0, 0, 0)
GRID_COLOR = (40, 40, 40)
WHITE = (255, 255, 255)
UI_TEXT_COLOR = (220, 220, 220)

# Neon Colors for the Tetrominoes
CYAN = (0, 255, 255)      # I
BLUE = (0, 0, 255)        # J
ORANGE = (255, 165, 0)    # L
YELLOW = (255, 255, 0)    # O
GREEN = (0, 255, 0)       # S
PURPLE = (160, 32, 240)   # T
RED = (255, 0, 0)         # Z

SHAPE_COLORS = [CYAN, BLUE, ORANGE, YELLOW, GREEN, PURPLE, RED]

# --- Scoring System ---
SCORE_SINGLE = 100
SCORE_DOUBLE = 300
SCORE_TRIPLE = 500
SCORE_TETRIS = 800

# Base fall speed configuration
INITIAL_FALL_SPEED_MS = 800
SPEED_DECREMENT_PER_LEVEL = 50
MIN_FALL_SPEED_MS = 100

# Leveling up
LINES_PER_LEVEL = 10
