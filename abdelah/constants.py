# Game Constants
import pygame

# Screen settings
SCREEN_WIDTH = 1024
SCREEN_HEIGHT = 768
FPS = 60

# Maze settings
MAZE_WIDTH = 50
MAZE_HEIGHT = 40
CELL_SIZE = 32

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRAY = (128, 128, 128)
DARK_GRAY = (64, 64, 64)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
ORANGE = (255, 165, 0)
PURPLE = (128, 0, 128)

# Player settings
PLAYER_SPEED = 150  # pixels per second
PLAYER_MAX_HP = 100
PLAYER_LIVES = 3
PLAYER_DAMAGE_COOLDOWN = 1000  # milliseconds
PLAYER_RESPAWN_INVULNERABILITY = 2000  # milliseconds

# Zombie settings
ZOMBIE_SPEED = 80  # pixels per second
ZOMBIE_DETECTION_RANGE = 200
ZOMBIE_ATTACK_RANGE = 35
ZOMBIE_DAMAGE = 20
ZOMBIE_ATTACK_COOLDOWN = 1500  # milliseconds

# Game settings
KEYS_TO_COLLECT = 3
INITIAL_ZOMBIE_COUNT = 3
ZOMBIES_PER_KEY = 2  # Additional zombies spawned per key collected

# Camera settings
CAMERA_SMOOTHING = 0.1

# UI settings
HEALTH_BAR_WIDTH = 200
HEALTH_BAR_HEIGHT = 20
UI_FONT_SIZE = 36
SMALL_FONT_SIZE = 24