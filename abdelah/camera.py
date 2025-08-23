import pygame
from constants import *
from utils import lerp, clamp

class Camera:
    def __init__(self):
        self.x = 0
        self.y = 0
        self.target_x = 0
        self.target_y = 0
        self.shake_x = 0
        self.shake_y = 0
        self.shake_intensity = 0
        self.shake_duration = 0
        self.shake_timer = 0
    
    def set_target(self, target_x, target_y):
        """Set the camera target position (usually player position)"""
        # Center the camera on the target
        self.target_x = target_x - SCREEN_WIDTH // 2
        self.target_y = target_y - SCREEN_HEIGHT // 2
    
    def update(self, dt, maze_width, maze_height):
        """Update camera position with smooth following"""
        # Smooth camera movement
        self.x = lerp(self.x, self.target_x, CAMERA_SMOOTHING)
        self.y = lerp(self.y, self.target_y, CAMERA_SMOOTHING)
        
        # Clamp camera to maze boundaries
        max_x = maze_width * CELL_SIZE - SCREEN_WIDTH
        max_y = maze_height * CELL_SIZE - SCREEN_HEIGHT
        
        self.x = clamp(self.x, 0, max(0, max_x))
        self.y = clamp(self.y, 0, max(0, max_y))
        
        # Update screen shake
        if self.shake_timer > 0:
            self.shake_timer -= dt * 1000  # Convert to milliseconds
            
            # Calculate shake intensity (decreases over time)
            shake_factor = self.shake_timer / self.shake_duration
            current_intensity = self.shake_intensity * shake_factor
            
            # Generate random shake offset
            import random
            self.shake_x = random.uniform(-current_intensity, current_intensity)
            self.shake_y = random.uniform(-current_intensity, current_intensity)
        else:
            self.shake_x = 0
            self.shake_y = 0
    
    def add_shake(self, intensity=10, duration=200):
        """Add screen shake effect"""
        self.shake_intensity = intensity
        self.shake_duration = duration
        self.shake_timer = duration
    
    def get_offset(self):
        """Get the current camera offset including shake"""
        return (int(self.x + self.shake_x), int(self.y + self.shake_y))
    
    def world_to_screen(self, world_x, world_y):
        """Convert world coordinates to screen coordinates"""
        cam_x, cam_y = self.get_offset()
        return (world_x - cam_x, world_y - cam_y)
    
    def screen_to_world(self, screen_x, screen_y):
        """Convert screen coordinates to world coordinates"""
        cam_x, cam_y = self.get_offset()
        return (screen_x + cam_x, screen_y + cam_y)
    
    def is_visible(self, world_x, world_y, width=32, height=32):
        """Check if an object at world position is visible on screen"""
        screen_x, screen_y = self.world_to_screen(world_x, world_y)
        return (screen_x + width > 0 and screen_x < SCREEN_WIDTH and
                screen_y + height > 0 and screen_y < SCREEN_HEIGHT)