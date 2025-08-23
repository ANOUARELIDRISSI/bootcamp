import pygame
import os
from constants import *
from utils import clamp

class Player:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.start_x = x
        self.start_y = y
        # Rectangle de collision plus petit (20x20)
        self.rect = pygame.Rect(x - 10, y - 10, 20, 20)
        self.hp = PLAYER_MAX_HP
        self.max_hp = PLAYER_MAX_HP
        self.lives = PLAYER_LIVES
        self.keys_collected = 0
        self.damage_timer = 0
        self.invulnerable_timer = 0
        self.alive = True
        
        # Movement
        self.velocity_x = 0
        self.velocity_y = 0
        
        # Load sprite
        self.sprite = None
        self.load_sprite()
        
        # Visual effects
        self.damage_flash = False
        self.flash_timer = 0
    
    def load_sprite(self):
        """Load player sprite"""
        try:
            sprite_path = os.path.join('assets', 'player.png')
            if os.path.exists(sprite_path):
                self.sprite = pygame.image.load(sprite_path)
                self.sprite = pygame.transform.scale(self.sprite, (32, 32))
            else:
                # Create a simple colored rectangle if sprite not found
                self.sprite = pygame.Surface((32, 32))
                self.sprite.fill(BLUE)
        except:
            # Fallback to colored rectangle
            self.sprite = pygame.Surface((32, 32))
            self.sprite.fill(BLUE)
    
    def update(self, dt, keys_pressed, maze):
        """Update player state"""
        # Update timers
        if self.damage_timer > 0:
            self.damage_timer -= dt * 1000
        
        if self.invulnerable_timer > 0:
            self.invulnerable_timer -= dt * 1000
        
        if self.flash_timer > 0:
            self.flash_timer -= dt * 1000
            if self.flash_timer <= 0:
                self.damage_flash = False
        
        if not self.alive:
            return
        
        # Handle movement
        self.handle_movement(dt, keys_pressed, maze)
        
        # Check key collection
        if maze.collect_key(self.rect):
            self.keys_collected += 1
    
    def handle_movement(self, dt, keys_pressed, maze):
        """Handle player movement with collision detection"""
        # Calculate desired velocity based on input
        desired_vel_x = 0
        desired_vel_y = 0
        
        if keys_pressed[pygame.K_LEFT]:
            desired_vel_x = -PLAYER_SPEED
        elif keys_pressed[pygame.K_RIGHT]:
            desired_vel_x = PLAYER_SPEED
            
        if keys_pressed[pygame.K_UP]:
            desired_vel_y = -PLAYER_SPEED
        elif keys_pressed[pygame.K_DOWN]:
            desired_vel_y = PLAYER_SPEED
        
        # Diagonal movement normalization
        if desired_vel_x != 0 and desired_vel_y != 0:
            desired_vel_x *= 0.707  # 1/sqrt(2)
            desired_vel_y *= 0.707
        
        # Update velocity with acceleration/deceleration
        acceleration = 800 * dt  # pixels per second squared
        deceleration = 1000 * dt
        
        # X velocity
        if desired_vel_x != 0:
            if abs(desired_vel_x - self.velocity_x) < acceleration:
                self.velocity_x = desired_vel_x
            else:
                if desired_vel_x > self.velocity_x:
                    self.velocity_x += acceleration
                else:
                    self.velocity_x -= acceleration
        else:
            if abs(self.velocity_x) < deceleration:
                self.velocity_x = 0
            elif self.velocity_x > 0:
                self.velocity_x -= deceleration
            else:
                self.velocity_x += deceleration
        
        # Y velocity
        if desired_vel_y != 0:
            if abs(desired_vel_y - self.velocity_y) < acceleration:
                self.velocity_y = desired_vel_y
            else:
                if desired_vel_y > self.velocity_y:
                    self.velocity_y += acceleration
                else:
                    self.velocity_y -= acceleration
        else:
            if abs(self.velocity_y) < deceleration:
                self.velocity_y = 0
            elif self.velocity_y > 0:
                self.velocity_y -= deceleration
            else:
                self.velocity_y += deceleration
        
        # Apply movement with collision detection
        # Move X
        new_x = self.x + self.velocity_x * dt
        # Rectangle de collision plus petit (20x20)
        test_rect = pygame.Rect(new_x - 10, self.y - 10, 20, 20)
        if not maze.check_collision(test_rect):
            self.x = new_x
            self.rect.centerx = self.x
        else:
            self.velocity_x = 0

        # Move Y
        new_y = self.y + self.velocity_y * dt
        test_rect = pygame.Rect(self.x - 10, new_y - 10, 20, 20)
        if not maze.check_collision(test_rect):
            self.y = new_y
            self.rect.centery = self.y
        else:
            self.velocity_y = 0
    
    def take_damage(self, damage):
        """Apply damage to player"""
        if self.damage_timer <= 0 and self.invulnerable_timer <= 0 and self.alive:
            self.hp -= damage
            self.damage_timer = PLAYER_DAMAGE_COOLDOWN
            self.damage_flash = True
            self.flash_timer = 200  # Flash for 200ms
            
            if self.hp <= 0:
                self.die()
                return True  # Indicate player died
        return False
    
    def die(self):
        """Handle player death"""
        self.alive = False
        self.lives -= 1
        
        if self.lives > 0:
            # Player will respawn
            pass
        else:
            # Game over
            pass
    
    def respawn(self):
        """Respawn the player"""
        if self.lives > 0:
            self.x = self.start_x
            self.y = self.start_y
            self.rect.centerx = self.x
            self.rect.centery = self.y
            self.hp = self.max_hp
            self.alive = True
            self.velocity_x = 0
            self.velocity_y = 0
            self.invulnerable_timer = PLAYER_RESPAWN_INVULNERABILITY
            self.damage_timer = 0
            self.damage_flash = False
            self.flash_timer = 0
    
    def reset(self):
        """Reset player to initial state"""
        self.x = self.start_x
        self.y = self.start_y
        self.rect.centerx = self.x
        self.rect.centery = self.y
        self.hp = self.max_hp
        self.lives = PLAYER_LIVES
        self.keys_collected = 0
        self.alive = True
        self.velocity_x = 0
        self.velocity_y = 0
        self.damage_timer = 0
        self.invulnerable_timer = 0
        self.damage_flash = False
        self.flash_timer = 0
    
    def draw(self, screen, camera_x, camera_y):
        """Draw the player"""
        if not self.alive:
            return
        
        screen_x = self.x - 16 - camera_x
        screen_y = self.y - 16 - camera_y
        
        # Apply invulnerability flashing
        if self.invulnerable_timer > 0:
            # Flash every 100ms
            if int(self.invulnerable_timer / 100) % 2 == 0:
                return  # Skip drawing for flashing effect
        
        # Apply damage flash effect
        sprite_to_draw = self.sprite.copy()
        if self.damage_flash:
            # Tint red when taking damage
            red_overlay = pygame.Surface((32, 32))
            red_overlay.fill(RED)
            red_overlay.set_alpha(128)
            sprite_to_draw.blit(red_overlay, (0, 0))
        
        screen.blit(sprite_to_draw, (screen_x, screen_y))
        
        # Draw collision rectangle for debugging (optional)
        # pygame.draw.rect(screen, GREEN, 
        #                 (self.rect.x - camera_x, self.rect.y - camera_y, self.rect.width, self.rect.height), 2)