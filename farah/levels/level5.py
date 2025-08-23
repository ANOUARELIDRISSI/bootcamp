import pygame
from platform import Platform
from coin import Coin
from levels.level1 import Enemy

def create_level5():
    platforms = [
        Platform(0, 500, 800, 50, collidable=True),
        Platform(60, 410, 60, 20, collidable=True),
        Platform(140, 320, 60, 20, collidable=True),
        Platform(220, 230, 60, 20, collidable=True),
        Platform(300, 140, 60, 20, collidable=True),
        Platform(380, 50, 60, 20, collidable=True),
    ]
    enemies = [
        Enemy(350, 468),
        Enemy(600, 468),
        Enemy(200, 468),
        Enemy(500, 468),
        Enemy(100, 468),
    ]
    coins = [
        Coin(60+40-10, 410-25),
        Coin(140+40-10, 320-25),
        Coin(220+40-10, 230-25),
        Coin(300+40-10, 140-25),
        Coin(380+40-10, 50-25),
    ]
    door = pygame.Rect(750, 452, 32, 48)
    return platforms, enemies, door, coins
