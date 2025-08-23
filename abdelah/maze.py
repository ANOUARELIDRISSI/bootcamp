import random
import pygame
from constants import *

class Maze:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.maze = self.generate_maze()
        self.keys = []
        self.key_rects = []
        self.generate_keys()
    
    def generate_maze(self):
        """Generate a maze using recursive backtracking algorithm"""
        # Initialize maze with walls (1) and paths (0)
        maze = [[1 for _ in range(self.width)] for _ in range(self.height)]
        
        def carve_path(x, y):
            maze[y][x] = 0
            directions = [(0, 2), (2, 0), (0, -2), (-2, 0)]  # Right, Down, Left, Up
            random.shuffle(directions)
            
            for dx, dy in directions:
                nx, ny = x + dx, y + dy
                if (0 < nx < self.width - 1 and 
                    0 < ny < self.height - 1 and 
                    maze[ny][nx] == 1):
                    # Carve the wall between current and next cell
                    maze[y + dy // 2][x + dx // 2] = 0
                    carve_path(nx, ny)
        
        # Start carving from position (1, 1)
        carve_path(1, 1)
        
        # Ensure start position is clear
        maze[1][1] = 0
        
        # Add some random openings for more interesting gameplay
        for _ in range(self.width + self.height):
            x = random.randint(1, self.width - 2)
            y = random.randint(1, self.height - 2)
            if random.random() < 0.1:  # 10% chance to remove a wall
                maze[y][x] = 0
        
        return maze
    
    def generate_keys(self):
        """Generate key positions in the maze"""
        self.keys = []
        self.key_rects = []
        
        # Find valid positions for keys (far from start)
        start_pos = (CELL_SIZE + CELL_SIZE // 2, CELL_SIZE + CELL_SIZE // 2)
        valid_positions = []
        
        for y in range(len(self.maze)):
            for x in range(len(self.maze[0])):
                if self.maze[y][x] == 0:  # Walkable cell
                    pos = (x * CELL_SIZE + CELL_SIZE // 2, y * CELL_SIZE + CELL_SIZE // 2)
                    if self.distance(start_pos, pos) > 200:  # Far from start
                        valid_positions.append(pos)
        
        # Select random positions for keys
        if len(valid_positions) < KEYS_TO_COLLECT:
            valid_positions = [(x * CELL_SIZE + CELL_SIZE // 2, y * CELL_SIZE + CELL_SIZE // 2) 
                             for y in range(len(self.maze)) for x in range(len(self.maze[0])) 
                             if self.maze[y][x] == 0]
        
        selected_positions = random.sample(valid_positions, min(KEYS_TO_COLLECT, len(valid_positions)))
        
        for pos in selected_positions:
            self.keys.append(pos)
            key_rect = pygame.Rect(pos[0] - 8, pos[1] - 8, 16, 16)
            self.key_rects.append(key_rect)
    
    def distance(self, pos1, pos2):
        """Calculate distance between two points"""
        return ((pos1[0] - pos2[0])**2 + (pos1[1] - pos2[1])**2)**0.5
    
    def is_wall(self, x, y):
        """Check if a position is a wall"""
        maze_x = int(x // CELL_SIZE)
        maze_y = int(y // CELL_SIZE)
        
        if (maze_x < 0 or maze_x >= self.width or 
            maze_y < 0 or maze_y >= self.height):
            return True
        
        return self.maze[maze_y][maze_x] == 1
    
    def get_wall_rects(self, camera_x, camera_y, screen_width, screen_height):
        """Get wall rectangles visible on screen"""
        wall_rects = []
        
        # Calculate visible area with some buffer
        start_x = max(0, int((camera_x - 100) // CELL_SIZE))
        end_x = min(self.width, int((camera_x + screen_width + 100) // CELL_SIZE) + 1)
        start_y = max(0, int((camera_y - 100) // CELL_SIZE))
        end_y = min(self.height, int((camera_y + screen_height + 100) // CELL_SIZE) + 1)
        
        for y in range(start_y, end_y):
            for x in range(start_x, end_x):
                if self.maze[y][x] == 1:
                    rect = pygame.Rect(x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
                    wall_rects.append(rect)
        
        return wall_rects
    
    def check_collision(self, rect):
        """Check collision with walls"""
        # Get the cells that the rectangle overlaps
        left = max(0, int(rect.left // CELL_SIZE))
        right = min(self.width - 1, int(rect.right // CELL_SIZE))
        top = max(0, int(rect.top // CELL_SIZE))
        bottom = min(self.height - 1, int(rect.bottom // CELL_SIZE))
        
        for y in range(top, bottom + 1):
            for x in range(left, right + 1):
                if self.maze[y][x] == 1:
                    wall_rect = pygame.Rect(x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
                    if rect.colliderect(wall_rect):
                        return True
        
        return False
    
    def collect_key(self, player_rect):
        """Check if player collects a key"""
        for i, key_rect in enumerate(self.key_rects):
            if player_rect.colliderect(key_rect):
                self.keys.pop(i)
                self.key_rects.pop(i)
                return True
        return False
    
    def draw(self, screen, camera_x, camera_y):
        """Draw the maze"""
        # Calculate visible area
        start_x = max(0, int(camera_x // CELL_SIZE))
        end_x = min(self.width, int((camera_x + SCREEN_WIDTH) // CELL_SIZE) + 1)
        start_y = max(0, int(camera_y // CELL_SIZE))
        end_y = min(self.height, int((camera_y + SCREEN_HEIGHT) // CELL_SIZE) + 1)
        
        # Draw walls
        for y in range(start_y, end_y):
            for x in range(start_x, end_x):
                screen_x = x * CELL_SIZE - camera_x
                screen_y = y * CELL_SIZE - camera_y
                
                if self.maze[y][x] == 1:  # Wall
                    pygame.draw.rect(screen, DARK_GRAY, 
                                   (screen_x, screen_y, CELL_SIZE, CELL_SIZE))
                    # Add border for better visibility
                    pygame.draw.rect(screen, GRAY, 
                                   (screen_x, screen_y, CELL_SIZE, CELL_SIZE), 1)
                else:  # Floor
                    pygame.draw.rect(screen, BLACK, 
                                   (screen_x, screen_y, CELL_SIZE, CELL_SIZE))
        
        # Draw keys
        for key_pos in self.keys:
            screen_x = key_pos[0] - camera_x
            screen_y = key_pos[1] - camera_y
            
            if (-20 <= screen_x <= SCREEN_WIDTH + 20 and 
                -20 <= screen_y <= SCREEN_HEIGHT + 20):
                # Draw key with glow effect
                pygame.draw.circle(screen, YELLOW, (int(screen_x), int(screen_y)), 12)
                pygame.draw.circle(screen, ORANGE, (int(screen_x), int(screen_y)), 8)
                pygame.draw.circle(screen, YELLOW, (int(screen_x), int(screen_y)), 4)