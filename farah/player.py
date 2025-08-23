import pygame
import time
from config import *

class Player:
    def __init__(self, x, y):
        self.width = 32
        self.height = 48
        # Utilisez uniquement self.rect pour la position
        self.rect = pygame.Rect(x, y, self.width, self.height)
        self.vel_x = 0
        self.vel_y = 0
        self.on_ground = False
        self.lives = PLAYER_LIVES
        self.score = 0
        self.facing_right = True
        self.jump_sound_played = False
        self.animation_timer = 0
        self.animation_frame = 0
        self.velocity_y = 0
        self.jumping = False
        self.jump_start_time = None
        self.is_custom_jumping = False

        try:
            self.image = pygame.image.load("assets/images/masso.png").convert_alpha()
            self.image = pygame.transform.scale(self.image, (self.width, self.height))
            print("Image joueur chargée avec succès.")
        except Exception as e:
            print(f"Erreur chargement image joueur: {e} (Vérifiez le chemin et le fichier masso.png)")
            self.image = None

        print(f"Position initiale joueur: x={self.rect.x}, y={self.rect.y}")

    def update(self, keys, platforms, dt=1/60):
        dx = 0
        # Mouvement fluide
        if keys[pygame.K_LEFT]:
            dx -= PLAYER_SPEED * dt
        if keys[pygame.K_RIGHT]:
            dx += PLAYER_SPEED * dt

        # Détection du sol ou plateforme
        self.on_ground = False
        for platform in platforms:
            if getattr(platform, "collidable", True) and \
               self.rect.bottom == platform.rect.top and \
               self.rect.right > platform.rect.left and \
               self.rect.left < platform.rect.right:
                self.on_ground = True
                break
        # Saut Mario
        if self.on_ground and keys[pygame.K_UP]:
            self.velocity_y = JUMP_VELOCITY

        # Gravité
        self.velocity_y += GRAVITY * dt
        dy = self.velocity_y * dt

        # Déplacement horizontal
        self.rect.x += int(dx)
        self.handle_horizontal_collisions(int(dx), platforms)

        # Déplacement vertical
        self.rect.y += int(dy)
        self.handle_vertical_collisions(int(dy), platforms)

        # Empêche de tomber sous le sol
        if self.rect.bottom > 500:
            self.rect.bottom = 500
            self.velocity_y = 0

        # Debug position
        print(f"Position joueur après update: x={self.rect.x}, y={self.rect.y}")

    def handle_horizontal_collisions(self, dx, platforms):
        for platform in platforms:
            if not getattr(platform, "collidable", True):
                continue
            if self.rect.colliderect(platform.rect):
                if dx > 0:  # Moving right
                    self.rect.right = platform.rect.left
                elif dx < 0:  # Moving left
                    self.rect.left = platform.rect.right

    def handle_vertical_collisions(self, dy, platforms):
        for platform in platforms:
            if not getattr(platform, "collidable", True):
                continue
            if self.rect.colliderect(platform.rect):
                if dy > 0:  # Falling down
                    self.rect.bottom = platform.rect.top
                    self.velocity_y = 0
                    self.jumping = False  # Réinitialise le saut quand le joueur touche une plateforme
                elif dy < 0:  # Jumping up
                    self.rect.top = platform.rect.bottom
                    self.velocity_y = 0
                break
        # Correction : réinitialise le saut si le joueur touche le sol principal
        if self.rect.bottom == 500:
            self.jumping = False

    def draw(self, surface):
        screen_x = self.rect.x
        print(f"Affichage joueur à x={screen_x}, y={self.rect.y}, image={'OK' if self.image else 'None'}")
        # Affiche l'image à la position réelle, sinon rectangle rouge
        if self.image:
            surface.blit(self.image, (screen_x, self.rect.y))
        else:
            color = (255, 0, 0)
            pygame.draw.rect(surface, color, (screen_x, self.rect.y, self.rect.width, self.rect.height))