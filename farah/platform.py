import pygame
from config import *

class Platform:
    def __init__(self, x, y, width, height):
        self.rect = pygame.Rect(x, y, width, height)

    def draw(self, surface):
        pygame.draw.rect(surface, GREEN, self.rect)

    def update(self):
        pass  # Platforms don't need to update themselves

    def collide(self, sprite):
        return self.rect.colliderect(sprite.rect)