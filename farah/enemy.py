import pygame
import random
from config import *

class Enemy:
    def __init__(self, x, y):
        self.width = 30
        self.height = 30
        self.x = x
        self.y = y
        self.vel_x = random.choice([-100, 100])
        self.vel_y = 0
        self.alive = True
        self.on_ground = False
        self.patrol_start = x - 100
        self.patrol_end = x + 100

        # Chargement de l'image avec gestion d'erreur
        try:
            self.image = pygame.image.load('assets/images/enemy.png').convert_alpha()
            self.image = pygame.transform.scale(self.image, (32, 32))
        except Exception as e:
            print(f"Erreur chargement image ennemi: {e}")
            self.image = None

    def update(self):
        self.rect.x -= self.speed
        if self.rect.right < 0:
            self.rect.left = WIDTH
            self.rect.y = random.randint(50, HEIGHT - 50)

    def draw(self, surface, camera_x=0):
        if not self.alive:
            return

        screen_x = self.x - camera_x
        if self.image:
            surface.blit(self.image, (screen_x, self.y))
        else:
            # Dessin de secours si l'image est absente
            pygame.draw.rect(surface, RED, (screen_x, self.y, self.width, self.height))
            # ...dessin des détails...

    def reset(self, x, y):
        self.rect.topleft = (x, y)
        self.speed = random.randint(2, 5)