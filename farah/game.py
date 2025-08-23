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
        self.max_levels = 5
        self.attempts = 3
        self.level = self.load_level(self.level_index)
        self.coins = []
        self.score = 0

    def load_level(self, index):
        # Import dynamique des niveaux
        if index == 0:
            from levels.level1 import create_level1
            platforms, enemies, door, coins = create_level1()
        elif index == 1:
            from levels.level2 import create_level2
            platforms, enemies, door, coins = create_level2()
        elif index == 2:
            from levels.level3 import create_level3
            platforms, enemies, door, coins = create_level3()
        elif index == 3:
            from levels.level4 import create_level4
            platforms, enemies, door, coins = create_level4()
        elif index == 4:
            from levels.level5 import create_level5
            platforms, enemies, door, coins = create_level5()
        else:
            from levels.level1 import create_level1
            platforms, enemies, door, coins = create_level1()
        self.coins = coins
        return platforms, enemies, door

    def new(self):
        self.player = Player(50, 452)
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
        # Gestion des pièces
        for coin in self.coins[:]:
            if self.player.rect.colliderect(coin.rect):
                self.coins.remove(coin)
                self.score += 1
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
        for coin in self.coins:
            coin.draw(self.screen)
        # Affichage du score
        font = pygame.font.SysFont(None, 36)
        score_text = font.render(f"Coins: {self.score}", True, (255, 215, 0))
        self.screen.blit(score_text, (20, 20))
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