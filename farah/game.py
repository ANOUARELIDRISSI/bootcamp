import pygame
from player import Player
from background import Background
from levels.level1 import create_level1
from config import *

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Super Masso")
        self.clock = pygame.time.Clock()
        self.running = True
        self.player = Player(50, 452)  # Position sur le sol
        self.background = Background(SCREEN_WIDTH, SCREEN_HEIGHT)
        self.level_index = 0
        self.max_levels = 2  # Mettez à jour selon le nombre de niveaux
        self.attempts = 3
        self.level = self.load_level(self.level_index)

    def load_level(self, index):
        from levels.level1 import create_level1
        # Ajoutez d'autres niveaux ici si besoin
        return create_level1()

    def new(self):
        self.player = Player(50, 452)  # Position sur le sol
        self.level = self.load_level(self.level_index)

    def run(self):
        while self.running:
            dt = self.clock.tick(FPS) / 1000.0  # Correction ici
            self.events()
            self.update(dt)  # Correction ici
            self.draw()

    def events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

    def update(self, dt):
        platforms, enemies, door = self.level
        keys = pygame.key.get_pressed()
        self.player.update(keys, platforms, dt)
        self.background.update()
        for enemy in enemies:
            enemy.update()
            if self.player.rect.colliderect(enemy.rect):
                self.attempts -= 1
                print("Game Over !")
                if self.attempts > 0:
                    self.new()
                else:
                    self.show_game_over()
                    self.running = False
                return
        if self.player.rect.colliderect(door):
            print("Bravo, tu as gagné le niveau !")
            self.level_index += 1
            if self.level_index < self.max_levels:
                self.new()
            else:
                self.show_victory()
                self.running = False

    def draw(self):
        self.background.draw(self.screen)
        platforms, enemies, door = self.level
        for platform in platforms:
            platform.draw(self.screen)  # Correction : retirez camera_x
        for enemy in enemies:
            enemy.draw(self.screen)  # Correction : retirez camera_x
        pygame.draw.rect(self.screen, (255, 255, 0), door)  # Porte jaune
        self.player.draw(self.screen)  # Correction : retirez camera_x
        # Affiche le nombre de vies
        font = pygame.font.SysFont(None, 36)
        text = font.render(f"Vies : {self.attempts}", True, (255, 0, 0))
        self.screen.blit(text, (10, 10))
        pygame.display.flip()

    def show_game_over(self):
        print("Tu as perdu toutes tes vies !")

    def show_victory(self):
        print("Bravo, tu as fini le jeu !")

    def show_start_screen(self):
        pass  # Implement start screen if needed

    def show_go_screen(self):
        pass  # Implement game over screen if needed

game = Game()
game.show_start_screen()
while game.running:
    game.new()
    game.run()
    game.show_go_screen()

pygame.quit()