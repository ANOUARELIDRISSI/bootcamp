import pygame
from platform import Platform
from coin import Coin
from levels.level1 import Enemy

def create_level3():
    platforms = [
        Platform(0, 500, 800, 50, collidable=True),
        Platform(100, 410, 60, 20, collidable=True),
        Platform(250, 320, 60, 20, collidable=True),
        Platform(400, 230, 60, 20, collidable=True),
        Platform(550, 140, 60, 20, collidable=True),
        Platform(700, 50, 60, 20, collidable=True),
    ]
    enemies = [
        Enemy(350, 468),
        Enemy(600, 468),
        Enemy(200, 468),
    ]
    coins = [
        Coin(100+40-10, 410-25),
        Coin(250+40-10, 320-25),
        Coin(400+40-10, 230-25),
        Coin(550+40-10, 140-25),
        Coin(700+40-10, 50-25),
    ]
    door = pygame.Rect(750, 452, 32, 48)
    return platforms, enemies, door, coins
