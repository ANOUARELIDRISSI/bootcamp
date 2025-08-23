import pygame
from platform import Platform

# Define the Platform class
class Platform:
    def __init__(self, x, y, width, height, collidable=True):
        self.rect = pygame.Rect(x, y, width, height)
        self.collidable = collidable

    def draw(self, surface):
        # Bloc façon Mario (marron/orange)
        pygame.draw.rect(surface, (210, 105, 30), self.rect)
        pygame.draw.rect(surface, (160, 82, 45), self.rect, 3)
        pygame.draw.rect(surface, (160, 82, 45), self.rect, 3)
class Enemy:
    def __init__(self, x, y):
        self.width = 32
        self.height = 32
        self.rect = pygame.Rect(x, y, self.width, self.height)
        self.direction = 1  # 1 = droite, -1 = gauche
        self.speed = 2
        try:
            self.image = pygame.image.load("assets/images/enemy.png").convert_alpha()
            self.image = pygame.transform.scale(self.image, (self.width, self.height))
        except Exception as e:
            print(f"Erreur chargement image ennemi: {e}")
            self.image = None

    def update(self):
        self.rect.x += self.direction * self.speed
        # Rebondit sur les bords de l'écran
        if self.rect.left < 0 or self.rect.right > 800:
            self.direction *= -1

    def draw(self, surface):
        if self.image:
            surface.blit(self.image, (self.rect.x, self.rect.y))
        else:
            pygame.draw.rect(surface, (0, 0, 255), self.rect)   # Bloc flottant non collidable
def create_level1():
    platforms = [
        Platform(0, 500, 800, 50, collidable=True),
        Platform(200, 400, 60, 20, collidable=True),
        Platform(300, 350, 60, 20, collidable=True),
        Platform(400, 300, 60, 20, collidable=True),
        Platform(600, 450, 60, 20, collidable=True),
    ]
    enemies = [
        Enemy(350, 468),
    ]
    door = pygame.Rect(750, 452, 32, 48)  # Porte jaune à la fin du niveau
    return platforms, enemies, door