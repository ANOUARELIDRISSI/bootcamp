import pygame
from platform import Platform
from coin import Coin
from levels.level1 import Enemy

def create_level4():
    platforms = [
        Platform(0, 500, 800, 50, collidable=True),
        Platform(80, 410, 60, 20, collidable=True),
        Platform(200, 320, 60, 20, collidable=True),
        Platform(320, 230, 60, 20, collidable=True),
        Platform(440, 140, 60, 20, collidable=True),
        Platform(560, 50, 60, 20, collidable=True),
    ]
    enemies = [
        Enemy(350, 468),
        Enemy(600, 468),
        Enemy(200, 468),
        Enemy(500, 468),
    ]
    coins = [
        Coin(80+40-10, 410-25),
        Coin(200+40-10, 320-25),
        Coin(320+40-10, 230-25),
        Coin(440+40-10, 140-25),
        Coin(560+40-10, 50-25),
    ]
    door = pygame.Rect(750, 452, 32, 48)
    return platforms, enemies, door, coins
