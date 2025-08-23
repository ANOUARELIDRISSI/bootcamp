import math
import random
import pygame
from constants import *

def distance(pos1, pos2):
    """Calculate Euclidean distance between two points"""
    return math.sqrt((pos1[0] - pos2[0])**2 + (pos1[1] - pos2[1])**2)

def normalize_vector(vector):
    """Normalize a 2D vector"""
    length = math.sqrt(vector[0]**2 + vector[1]**2)
    if length == 0:
        return (0, 0)
    return (vector[0] / length, vector[1] / length)

def clamp(value, min_val, max_val):
    """Clamp a value between min and max"""
    return max(min_val, min(value, max_val))

def lerp(start, end, t):
    """Linear interpolation between start and end by factor t"""
    return start + (end - start) * t

def get_random_spawn_position(maze, cell_size, avoid_positions=None, min_distance=100):
    """Get a random valid spawn position in the maze"""
    if avoid_positions is None:
        avoid_positions = []
    
    attempts = 0
    while attempts < 100:  # Prevent infinite loops
        x = random.randint(1, len(maze[0]) - 2)
        y = random.randint(1, len(maze) - 2)
        
        # Check if position is walkable
        if maze[y][x] == 0:
            world_pos = (x * cell_size + cell_size // 2, y * cell_size + cell_size // 2)
            
            # Check minimum distance from avoid positions
            valid = True
            for avoid_pos in avoid_positions:
                if distance(world_pos, avoid_pos) < min_distance:
                    valid = False
                    break
            
            if valid:
                return world_pos
        
        attempts += 1
    
    # Fallback: return any valid position
    for y in range(1, len(maze) - 1):
        for x in range(1, len(maze[0]) - 1):
            if maze[y][x] == 0:
                return (x * cell_size + cell_size // 2, y * cell_size + cell_size // 2)
    
    return (cell_size, cell_size)  # Ultimate fallback

def screen_shake(intensity=10, duration=200):
    """Generate screen shake offset"""
    return (
        random.randint(-intensity, intensity),
        random.randint(-intensity, intensity)
    )

def point_in_rect(point, rect):
    """Check if a point is inside a rectangle"""
    return (rect.left <= point[0] <= rect.right and 
            rect.top <= point[1] <= rect.bottom)

def rects_overlap(rect1, rect2):
    """Check if two rectangles overlap"""
    return rect1.colliderect(rect2)