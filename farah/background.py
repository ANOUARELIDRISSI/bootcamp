import pygame
import random
import math
from config import *

class Background:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def update(self):
        pass  # Pas d'animation pour le fond statique

    def draw(self, surface):
        surface.fill((107, 140, 255))  # Bleu ciel
        # Dessin de collines
        pygame.draw.ellipse(surface, (80, 200, 120), (50, self.height-100, 200, 80))
        pygame.draw.ellipse(surface, (80, 200, 120), (300, self.height-120, 250, 100))
        # Dessin de nuages
        pygame.draw.ellipse(surface, (255, 255, 255), (150, 80, 60, 30))
        pygame.draw.ellipse(surface, (255, 255, 255), (180, 70, 80, 40))
        pygame.draw.ellipse(surface, (255, 255, 255), (500, 60, 90, 40))
        # ...ajoutez d'autres éléments si besoin...