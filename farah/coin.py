import pygame

class Coin:
    def __init__(self, x, y):
        self.width = 20
        self.height = 20
        self.rect = pygame.Rect(x, y, self.width, self.height)
        try:
            self.image = pygame.image.load("assets/images/coin.png").convert_alpha()
            self.image = pygame.transform.scale(self.image, (self.width, self.height))
        except Exception:
            self.image = None
    def draw(self, surface):
        if self.image:
            surface.blit(self.image, (self.rect.x, self.rect.y))
        else:
            pygame.draw.circle(surface, (255, 215, 0), self.rect.center, 10)
