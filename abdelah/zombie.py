import pygame
import os
import math
import random
from constants import *
from utils import distance, normalize_vector, get_random_spawn_position

class Zombie:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.rect = pygame.Rect(x - 16, y - 16, 32, 32)
        self.target_x = x
        self.target_y = y
        self.state = "wandering"  # "wandering", "chasing", "attacking"
        self.speed = ZOMBIE_SPEED
        self.detection_range = ZOMBIE_DETECTION_RANGE
        self.attack_range = ZOMBIE_ATTACK_RANGE
        self.attack_timer = 0
        self.wander_timer = 0
        self.wander_direction = (random.uniform(-1, 1), random.uniform(-1, 1))
        self.path = []
        self.path_index = 0
        
        # AI behavior timers
        self.behavior_timer = 0
        self.stuck_timer = 0
        self.last_position = (x, y)
        
        # Load sprite
        self.sprite = None
        self.load_sprite()
        
        # Visual effects
        self.alert_radius = 0
        self.alert_growing = True
    
    def load_sprite(self):
        """Load zombie sprite"""
        try:
            sprite_path = os.path.join('assets', 'zombie.png')
            if os.path.exists(sprite_path):
                self.sprite = pygame.image.load(sprite_path)
                self.sprite = pygame.transform.scale(self.sprite, (32, 32))
            else:
                # Create a simple colored rectangle if sprite not found
                self.sprite = pygame.Surface((32, 32))
                self.sprite.fill(RED)
        except:
            # Fallback to colored rectangle
            self.sprite = pygame.Surface((32, 32))
            self.sprite.fill(RED)
    
    def update(self, dt, player, maze):
        """Update zombie AI and behavior"""
        # Update timers
        if self.attack_timer > 0:
            self.attack_timer -= dt * 1000
        
        self.behavior_timer += dt * 1000
        
        # Check if stuck
        if distance((self.x, self.y), self.last_position) < 5:
            self.stuck_timer += dt * 1000
        else:
            self.stuck_timer = 0
            self.last_position = (self.x, self.y)
        
        # If stuck for too long, change direction
        if self.stuck_timer > 2000:  # 2 seconds
            self.wander_direction = (random.uniform(-1, 1), random.uniform(-1, 1))
            self.stuck_timer = 0
        
        if not player.alive:
            self.state = "wandering"
        else:
            # Check distance to player
            dist_to_player = distance((self.x, self.y), (player.x, player.y))
            
            # State machine
            if self.state == "wandering":
                if dist_to_player <= self.detection_range:
                    self.state = "chasing"
                    self.alert_radius = 0
                else:
                    self.wander(dt, maze)
            
            elif self.state == "chasing":
                if dist_to_player > self.detection_range * 1.5:  # Lose player
                    self.state = "wandering"
                    self.wander_timer = 0
                elif dist_to_player <= self.attack_range:
                    self.state = "attacking"
                else:
                    self.chase_player(dt, player, maze)
            
            elif self.state == "attacking":
                if dist_to_player > self.attack_range * 1.2:
                    self.state = "chasing"
                else:
                    self.attack_player(dt, player)
        
        # Update visual effects
        if self.state == "chasing":
            if self.alert_growing:
                self.alert_radius += dt * 100
                if self.alert_radius > 50:
                    self.alert_growing = False
            else:
                self.alert_radius -= dt * 100
                if self.alert_radius < 10:
                    self.alert_growing = True
    
    def wander(self, dt, maze):
        """Wander around randomly"""
        self.wander_timer += dt * 1000
        
        # Change direction every 2-4 seconds
        if self.wander_timer > random.randint(2000, 4000):
            self.wander_direction = (random.uniform(-1, 1), random.uniform(-1, 1))
            self.wander_timer = 0
        
        # Normalize direction
        length = math.sqrt(self.wander_direction[0]**2 + self.wander_direction[1]**2)
        if length > 0:
            norm_dir = (self.wander_direction[0] / length, self.wander_direction[1] / length)
        else:
            norm_dir = (1, 0)
        
        # Move at reduced speed when wandering
        wander_speed = self.speed * 0.3
        new_x = self.x + norm_dir[0] * wander_speed * dt
        new_y = self.y + norm_dir[1] * wander_speed * dt
        
        # Check collision
        test_rect = pygame.Rect(new_x - 16, new_y - 16, 32, 32)
        if not maze.check_collision(test_rect):
            self.x = new_x
            self.y = new_y
            self.rect.centerx = self.x
            self.rect.centery = self.y
        else:
            # Hit a wall, change direction
            self.wander_direction = (random.uniform(-1, 1), random.uniform(-1, 1))
    
    def chase_player(self, dt, player, maze):
        """Chase the player using simple pathfinding"""
        # Simple direct movement toward player
        dx = player.x - self.x
        dy = player.y - self.y
        distance_to_player = math.sqrt(dx*dx + dy*dy)
        
        if distance_to_player > 0:
            # Normalize direction
            norm_dx = dx / distance_to_player
            norm_dy = dy / distance_to_player
            
            # Move toward player
            new_x = self.x + norm_dx * self.speed * dt
            new_y = self.y + norm_dy * self.speed * dt
            
            # Check collision for X movement
            test_rect = pygame.Rect(new_x - 16, self.y - 16, 32, 32)
            can_move_x = not maze.check_collision(test_rect)
            
            # Check collision for Y movement
            test_rect = pygame.Rect(self.x - 16, new_y - 16, 32, 32)
            can_move_y = not maze.check_collision(test_rect)
            
            # Move in available directions
            if can_move_x:
                self.x = new_x
            elif can_move_y:
                # If can't move toward player in X, try sliding along walls
                self.x += norm_dx * self.speed * dt * 0.1
            
            if can_move_y:
                self.y = new_y
            elif can_move_x:
                # If can't move toward player in Y, try sliding along walls
                self.y += norm_dy * self.speed * dt * 0.1
            
            # If completely blocked, try alternative path
            if not can_move_x and not can_move_y:
                # Try moving perpendicular to the blocked direction
                perp_x = -norm_dy * self.speed * dt * 0.5
                perp_y = norm_dx * self.speed * dt * 0.5
                
                test_rect = pygame.Rect(self.x + perp_x - 16, self.y + perp_y - 16, 32, 32)
                if not maze.check_collision(test_rect):
                    self.x += perp_x
                    self.y += perp_y
                else:
                    # Try other perpendicular direction
                    test_rect = pygame.Rect(self.x - perp_x - 16, self.y - perp_y - 16, 32, 32)
                    if not maze.check_collision(test_rect):
                        self.x -= perp_x
                        self.y -= perp_y
            
            # Update rect position
            self.rect.centerx = self.x
            self.rect.centery = self.y
    
    def attack_player(self, dt, player):
        """Attack the player"""
        if self.attack_timer <= 0:
            # Deal damage to player
            if player.take_damage(ZOMBIE_DAMAGE):
                # Player died, return to wandering
                self.state = "wandering"
            
            self.attack_timer = ZOMBIE_ATTACK_COOLDOWN
    
    def draw(self, screen, camera_x, camera_y):
        """Draw the zombie"""
        screen_x = self.x - 16 - camera_x
        screen_y = self.y - 16 - camera_y
        
        # Only draw if visible on screen
        if (-50 <= screen_x <= SCREEN_WIDTH + 50 and 
            -50 <= screen_y <= SCREEN_HEIGHT + 50):
            
            # Draw detection range when chasing (for debugging/visual feedback)
            if self.state == "chasing":
                pygame.draw.circle(screen, (255, 0, 0, 30), 
                                 (int(self.x - camera_x), int(self.y - camera_y)), 
                                 int(self.alert_radius), 2)
            
            # Draw zombie sprite
            screen.blit(self.sprite, (screen_x, screen_y))
            
            # Draw attack indicator when attacking
            if self.state == "attacking" and self.attack_timer > ZOMBIE_ATTACK_COOLDOWN - 200:
                pygame.draw.circle(screen, RED, 
                                 (int(self.x - camera_x), int(self.y - camera_y)), 
                                 40, 3)

class ZombieManager:
    def __init__(self):
        self.zombies = []
    
    def spawn_zombies(self, count, maze, avoid_positions=None):
        """Spawn zombies in random valid positions"""
        if avoid_positions is None:
            avoid_positions = []
        
        for _ in range(count):
            pos = get_random_spawn_position(maze.maze, CELL_SIZE, avoid_positions, 150)
            zombie = Zombie(pos[0], pos[1])
            self.zombies.append(zombie)
            avoid_positions.append(pos)
    
    def update(self, dt, player, maze):
        """Update all zombies"""
        for zombie in self.zombies:
            zombie.update(dt, player, maze)
    
    def draw(self, screen, camera_x, camera_y):
        """Draw all zombies"""
        for zombie in self.zombies:
            zombie.draw(screen, camera_x, camera_y)
    
    def clear(self):
        """Clear all zombies"""
        self.zombies.clear()
    
    def get_zombie_count(self):
        """Get current zombie count"""
        return len(self.zombies)