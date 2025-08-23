import pygame
from constants import *

class UI:
    def __init__(self):
        self.font_large = pygame.font.Font(None, UI_FONT_SIZE)
        self.font_small = pygame.font.Font(None, SMALL_FONT_SIZE)
        self.game_over_timer = 0
        self.victory_timer = 0
        
        # UI elements
        self.health_bar_bg = pygame.Rect(20, 20, HEALTH_BAR_WIDTH, HEALTH_BAR_HEIGHT)
        self.health_bar = pygame.Rect(20, 20, HEALTH_BAR_WIDTH, HEALTH_BAR_HEIGHT)
    
    def update(self, dt):
        """Update UI timers and animations"""
        if self.game_over_timer > 0:
            self.game_over_timer -= dt * 1000
        
        if self.victory_timer > 0:
            self.victory_timer -= dt * 1000
    
    def draw_hud(self, screen, player, keys_remaining, zombie_count):
        """Draw the heads-up display"""
        # Health bar background
        pygame.draw.rect(screen, DARK_GRAY, self.health_bar_bg)
        pygame.draw.rect(screen, WHITE, self.health_bar_bg, 2)
        
        # Health bar fill
        health_percentage = max(0, player.hp / player.max_hp)
        health_width = int(HEALTH_BAR_WIDTH * health_percentage)
        
        # Color based on health level
        if health_percentage > 0.6:
            health_color = GREEN
        elif health_percentage > 0.3:
            health_color = YELLOW
        else:
            health_color = RED
        
        if health_width > 0:
            health_rect = pygame.Rect(20, 20, health_width, HEALTH_BAR_HEIGHT)
            pygame.draw.rect(screen, health_color, health_rect)
        
        # Health text
        health_text = f"HP: {player.hp}/{player.max_hp}"
        health_surface = self.font_small.render(health_text, True, WHITE)
        screen.blit(health_surface, (25, 25))
        
        # Lives counter
        lives_text = f"Lives: {player.lives}"
        lives_surface = self.font_small.render(lives_text, True, WHITE)
        screen.blit(lives_surface, (20, 50))
        
        # Keys counter
        keys_text = f"Keys: {player.keys_collected}/{KEYS_TO_COLLECT}"
        keys_surface = self.font_small.render(keys_text, True, YELLOW)
        screen.blit(keys_surface, (20, 75))
        
        # Keys remaining
        if keys_remaining > 0:
            remaining_text = f"Keys Remaining: {keys_remaining}"
            remaining_surface = self.font_small.render(remaining_text, True, ORANGE)
            screen.blit(remaining_surface, (20, 100))
        
        # Zombie counter (for debugging/info)
        zombie_text = f"Zombies: {zombie_count}"
        zombie_surface = self.font_small.render(zombie_text, True, RED)
        screen.blit(zombie_surface, (20, 125))
        
        # Instructions
        if player.keys_collected == 0:
            instruction_text = "Use arrow keys to move. Collect all keys to win!"
            instruction_surface = self.font_small.render(instruction_text, True, WHITE)
            text_rect = instruction_surface.get_rect()
            text_rect.centerx = SCREEN_WIDTH // 2
            screen.blit(instruction_surface, (text_rect.x, 20))
    
    def draw_game_over_screen(self, screen, player):
        """Draw game over screen"""
        # Semi-transparent overlay
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(180)
        overlay.fill(BLACK)
        screen.blit(overlay, (0, 0))
        
        # Game Over text
        if player.lives <= 0:
            game_over_text = "GAME OVER"
            color = RED
        else:
            game_over_text = "YOU DIED"
            color = ORANGE
        
        game_over_surface = self.font_large.render(game_over_text, True, color)
        text_rect = game_over_surface.get_rect()
        text_rect.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 100)
        screen.blit(game_over_surface, text_rect)
        
        # Stats
        stats = [
            f"Keys Collected: {player.keys_collected}/{KEYS_TO_COLLECT}",
            f"Lives Remaining: {player.lives}"
        ]
        
        y_offset = SCREEN_HEIGHT // 2 - 50
        for stat in stats:
            stat_surface = self.font_small.render(stat, True, WHITE)
            stat_rect = stat_surface.get_rect()
            stat_rect.centerx = SCREEN_WIDTH // 2
            stat_rect.y = y_offset
            screen.blit(stat_surface, stat_rect)
            y_offset += 30
        
        # Instructions
        if player.lives > 0:
            respawn_text = "Press SPACE to respawn"
            respawn_surface = self.font_small.render(respawn_text, True, GREEN)
            respawn_rect = respawn_surface.get_rect()
            respawn_rect.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50)
            screen.blit(respawn_surface, respawn_rect)
        
        restart_text = "Press R to restart or ESC to quit"
        restart_surface = self.font_small.render(restart_text, True, WHITE)
        restart_rect = restart_surface.get_rect()
        restart_rect.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 80)
        screen.blit(restart_surface, restart_rect)
    
    def draw_victory_screen(self, screen, player):
        """Draw victory screen"""
        # Semi-transparent overlay
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(180)
        overlay.fill(BLACK)
        screen.blit(overlay, (0, 0))
        
        # Victory text
        victory_text = "VICTORY!"
        victory_surface = self.font_large.render(victory_text, True, GREEN)
        text_rect = victory_surface.get_rect()
        text_rect.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 100)
        screen.blit(victory_surface, text_rect)
        
        # Congratulations
        congrats_text = "You collected all the keys!"
        congrats_surface = self.font_small.render(congrats_text, True, WHITE)
        congrats_rect = congrats_surface.get_rect()
        congrats_rect.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50)
        screen.blit(congrats_surface, congrats_rect)
        
        # Final stats
        stats = [
            f"Final Health: {player.hp}/{player.max_hp}",
            f"Lives Used: {PLAYER_LIVES - player.lives}",
            f"Keys Collected: {player.keys_collected}/{KEYS_TO_COLLECT}"
        ]
        
        y_offset = SCREEN_HEIGHT // 2
        for stat in stats:
            stat_surface = self.font_small.render(stat, True, WHITE)
            stat_rect = stat_surface.get_rect()
            stat_rect.centerx = SCREEN_WIDTH // 2
            stat_rect.y = y_offset
            screen.blit(stat_surface, stat_rect)
            y_offset += 25
        
        # Instructions
        restart_text = "Press R to play again or ESC to quit"
        restart_surface = self.font_small.render(restart_text, True, WHITE)
        restart_rect = restart_surface.get_rect()
        restart_rect.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 100)
        screen.blit(restart_surface, restart_rect)
    
    def draw_pause_screen(self, screen):
        """Draw pause screen"""
        # Semi-transparent overlay
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(128)
        overlay.fill(BLACK)
        screen.blit(overlay, (0, 0))
        
        # Paused text
        paused_text = "PAUSED"
        paused_surface = self.font_large.render(paused_text, True, WHITE)
        text_rect = paused_surface.get_rect()
        text_rect.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50)
        screen.blit(paused_surface, text_rect)
        
        # Instructions
        instructions = [
            "Press ESC to resume",
            "Press R to restart",
            "Press Q to quit"
        ]
        
        y_offset = SCREEN_HEIGHT // 2
        for instruction in instructions:
            instruction_surface = self.font_small.render(instruction, True, WHITE)
            instruction_rect = instruction_surface.get_rect()
            instruction_rect.centerx = SCREEN_WIDTH // 2
            instruction_rect.y = y_offset
            screen.blit(instruction_surface, instruction_rect)
            y_offset += 30
    
    def draw_main_menu(self, screen):
        """Draw main menu"""
        screen.fill(BLACK)
        
        # Title
        title_text = "ZOMBIE SURVIVAL"
        title_surface = self.font_large.render(title_text, True, RED)
        title_rect = title_surface.get_rect()
        title_rect.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 150)
        screen.blit(title_surface, title_rect)
        
        # Subtitle
        subtitle_text = "Collect all keys to escape!"
        subtitle_surface = self.font_small.render(subtitle_text, True, WHITE)
        subtitle_rect = subtitle_surface.get_rect()
        subtitle_rect.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 100)
        screen.blit(subtitle_surface, subtitle_rect)
        
        # Instructions
        instructions = [
            "Arrow Keys - Move",
            "Avoid the zombies!",
            "Collect 3 keys to win",
            "",
            "Press SPACE to start",
            "Press Q to quit"
        ]
        
        y_offset = SCREEN_HEIGHT // 2 - 50
        for instruction in instructions:
            if instruction:  # Skip empty lines
                color = GREEN if "SPACE" in instruction else WHITE
                instruction_surface = self.font_small.render(instruction, True, color)
                instruction_rect = instruction_surface.get_rect()
                instruction_rect.centerx = SCREEN_WIDTH // 2
                instruction_rect.y = y_offset
                screen.blit(instruction_surface, instruction_rect)
            y_offset += 25
    
    def draw_loading_screen(self, screen, progress=0):
        """Draw loading screen"""
        screen.fill(BLACK)
        
        # Loading text
        loading_text = "Generating Maze..."
        loading_surface = self.font_large.render(loading_text, True, WHITE)
        text_rect = loading_surface.get_rect()
        text_rect.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50)
        screen.blit(loading_surface, text_rect)
        
        # Progress bar
        progress_rect = pygame.Rect(SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT // 2, 200, 20)
        pygame.draw.rect(screen, DARK_GRAY, progress_rect)
        pygame.draw.rect(screen, WHITE, progress_rect, 2)
        
        if progress > 0:
            fill_width = int(200 * progress)
            fill_rect = pygame.Rect(SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT // 2, fill_width, 20)
            pygame.draw.rect(screen, GREEN, fill_rect)
        
        # Menu text
        menu_text = "Appuyez sur 'ESC' pour quitter le menu"
        menu_surface = self.font_small.render(menu_text, True, WHITE)
        menu_rect = menu_surface.get_rect()
        menu_rect.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50)
        screen.blit(menu_surface, menu_rect)
    
    def draw_menu(self, screen):
        screen.fill((30, 30, 30))
        title = self.font_large.render("Zombie Survival", True, (200, 255, 200))
        prompt = self.font_small.render("Appuyez sur ESPACE pour jouer", True, (255, 255, 255))
        screen.blit(title, (screen.get_width()//2 - title.get_width()//2, 120))
        screen.blit(prompt, (screen.get_width()//2 - prompt.get_width()//2, 200))

    def draw_loading(self, screen, progress):
        screen.fill((20, 20, 20))
        text = self.font_large.render("Chargement...", True, (255, 255, 100))
        bar_width = int(progress * 300)
        pygame.draw.rect(screen, (100, 255, 100), (screen.get_width()//2-150, 220, bar_width, 30))
        screen.blit(text, (screen.get_width()//2 - text.get_width()//2, 170))

    def draw_paused(self, screen):
        overlay = pygame.Surface(screen.get_size(), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 120))
        screen.blit(overlay, (0, 0))
        text = self.font_large.render("Pause", True, (255, 255, 255))
        screen.blit(text, (screen.get_width()//2 - text.get_width()//2, screen.get_height()//2 - 40))

    def draw_game_over(self, screen, player):
        screen.fill((50, 0, 0))
        text = self.font_large.render("Game Over", True, (255, 100, 100))
        info = self.font_small.render(f"Clés collectées: {player.keys_collected}", True, (255, 255, 255))
        prompt = self.font_small.render("Appuyez sur R pour recommencer", True, (255, 255, 255))
        screen.blit(text, (screen.get_width()//2 - text.get_width()//2, 120))
        screen.blit(info, (screen.get_width()//2 - info.get_width()//2, 180))
        screen.blit(prompt, (screen.get_width()//2 - prompt.get_width()//2, 240))

    def draw_victory(self, screen, player):
        screen.fill((0, 50, 0))
        text = self.font_large.render("Victoire !", True, (100, 255, 100))
        info = self.font_small.render(f"Clés collectées: {player.keys_collected}", True, (255, 255, 255))
        prompt = self.font_small.render("Appuyez sur R pour rejouer", True, (255, 255, 255))
        screen.blit(text, (screen.get_width()//2 - text.get_width()//2, 120))
        screen.blit(info, (screen.get_width()//2 - info.get_width()//2, 180))
        screen.blit(prompt, (screen.get_width()//2 - prompt.get_width()//2, 240))