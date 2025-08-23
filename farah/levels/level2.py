import pygame
from platform import Platform
from coin import Coin
from levels.level1 import Enemy

def create_level2():
    platforms = [
        Platform(0, 500, 800, 50, collidable=True),
        Platform(90, 430, 80, 20, collidable=True),
        Platform(190, 350, 80, 20, collidable=True),
        Platform(290, 270, 80, 20, collidable=True),
        Platform(390, 190, 80, 20, collidable=True),
    ]
    enemies = [
        Enemy(350, 468),
        Enemy(600, 468),
    ]
    coins = [
        Coin(90+40-10, 430-25),
        Coin(190+40-10, 350-25),
        Coin(290+40-10, 270-25),
        Coin(390+40-10, 190-25),
    ]
    door = pygame.Rect(750, 452, 32, 48)
    return platforms, enemies, door, coins
