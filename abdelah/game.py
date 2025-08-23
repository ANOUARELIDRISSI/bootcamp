import pygame
import sys
import random
from constants import *
from player import Player
from zombie import ZombieManager
from maze import Maze
from camera import Camera
from ui import UI
from utils import get_random_spawn_position

class GameState:
    MENU = "menu"
    LOADING = "loading"
    PLAYING = "playing"
    PAUSED = "paused"
    GAME_OVER = "game_over"
    VICTORY = "victory"

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Zombie Survival - Collect the Keys!")
        self.clock = pygame.time.Clock()
        
        # Game state
        self.state = GameState.MENU
        self.running = True
        
        # Game objects
        self.player = None
        self.zombie_manager = ZombieManager()
        self.maze = None
        self.camera = Camera()
        self.ui = UI()
        
        # Game variables
        self.respawn_timer = 0
        self.loading_progress = 0
        
        # Initialize first game
        self.reset_game()
    
    def reset_game(self):
        """Reset the game to initial state"""
        # Create new maze
        self.maze = Maze(MAZE_WIDTH, MAZE_HEIGHT)
        
        # Create player at starting position
        start_x = CELL_SIZE + CELL_SIZE // 2
        start_y = CELL_SIZE + CELL_SIZE // 2
        self.player = Player(start_x, start_y)
        
        # Clear zombies and spawn new ones
        self.zombie_manager.clear()
        player_pos = (self.player.x, self.player.y)
        self.zombie_manager.spawn_zombies(INITIAL_ZOMBIE_COUNT, self.maze, [player_pos])
        
        # Reset camera
        self.camera.set_target(self.player.x, self.player.y)
        
        # Reset timers
        self.respawn_timer = 0
    
    def handle_events(self):
        """Handle pygame events"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q:
                    self.running = False
                
                elif event.key == pygame.K_ESCAPE:
                    if self.state == GameState.PLAYING:
                        self.state = GameState.PAUSED
                    elif self.state == GameState.PAUSED:
                        self.state = GameState.PLAYING
                    elif self.state == GameState.MENU:
                        self.running = False
                
                elif event.key == pygame.K_SPACE:
                    if self.state == GameState.MENU:
                        self.state = GameState.LOADING
                        self.loading_progress = 0
                    elif self.state == GameState.GAME_OVER and self.player.lives > 0:
                        self.player.respawn()
                        self.state = GameState.PLAYING
                        self.camera.add_shake(5, 100)
                
                elif event.key == pygame.K_r:
                    if (self.state == GameState.GAME_OVER or 
                        self.state == GameState.VICTORY or 
                        self.state == GameState.PAUSED):
                        self.reset_game()
                        self.state = GameState.PLAYING
    
    def update(self, dt):
        """Update game logic"""
        if self.state == GameState.LOADING:
            # Simulate loading with progress
            self.loading_progress += dt * 2  # 0.5 second loading time
            if self.loading_progress >= 1.0:
                self.state = GameState.PLAYING

        elif self.state == GameState.PLAYING:
            # Update timers
            if self.respawn_timer > 0:
                self.respawn_timer -= dt * 1000

            keys_pressed = pygame.key.get_pressed()

            # Update player
            if self.player.alive:
                self.player.update(dt, keys_pressed, self.maze)

                # Check victory condition
                if self.player.keys_collected >= KEYS_TO_COLLECT:
                    self.state = GameState.VICTORY

                # Spawn additional zombies when keys are collected
                current_zombie_count = self.zombie_manager.get_zombie_count()
                expected_zombies = INITIAL_ZOMBIE_COUNT + (self.player.keys_collected * ZOMBIES_PER_KEY)

                if current_zombie_count < expected_zombies:
                    zombies_to_spawn = expected_zombies - current_zombie_count
                    player_pos = (self.player.x, self.player.y)
                    self.zombie_manager.spawn_zombies(zombies_to_spawn, self.maze, [player_pos])

            else:
                # Player is dead, start respawn timer
                if self.respawn_timer <= 0:
                    self.respawn_timer = 2000  # 2 seconds

                else:
                    self.respawn_timer -= dt * 1000
                    if self.respawn_timer <= 0:
                        if self.player.lives > 0:
                            self.player.respawn()
                            self.state = GameState.PLAYING
                            self.camera.add_shake(5, 100)
                        else:
                            self.state = GameState.GAME_OVER

            # Update zombies
            self.zombie_manager.update(dt, self.player, self.maze)

            # Update camera
            if self.player.alive:
                self.camera.set_target(self.player.x, self.player.y)

            self.camera.update(dt, self.maze.width, self.maze.height)

            # Check if player took damage for screen shake
            if hasattr(self.player, 'damage_flash') and self.player.damage_flash:
                if not hasattr(self, '_last_damage_flash') or not self._last_damage_flash:
                    self.camera.add_shake(15, 200)
                self._last_damage_flash = True
            else:
                self._last_damage_flash = False

    def render(self):
        """Render the game based on state"""
        self.screen.fill((0, 0, 0))
        if self.state == GameState.MENU:
            self.ui.draw_menu(self.screen)
        elif self.state == GameState.LOADING:
            self.ui.draw_loading(self.screen, self.loading_progress)
        elif self.state in [GameState.PLAYING, GameState.PAUSED]:
            # Draw maze, player, zombies, UI
            self.maze.draw(self.screen, self.camera.x, self.camera.y)
            self.zombie_manager.draw(self.screen, self.camera.x, self.camera.y)
            self.player.draw(self.screen, self.camera.x, self.camera.y)
            keys_remaining = KEYS_TO_COLLECT - self.player.keys_collected
            zombie_count = self.zombie_manager.get_zombie_count()
            self.ui.draw_hud(self.screen, self.player, keys_remaining, zombie_count)
            if self.state == GameState.PAUSED:
                self.ui.draw_paused(self.screen)
        elif self.state == GameState.GAME_OVER:
            self.ui.draw_game_over(self.screen, self.player)
        elif self.state == GameState.VICTORY:
            self.ui.draw_victory(self.screen, self.player)
        pygame.display.flip()

    def run(self):
        """Main game loop"""
        while self.running:
            dt = self.clock.tick(FPS) / 1000.0
            self.handle_events()
            self.update(dt)
            self.render()
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    game = Game()
    game.run()