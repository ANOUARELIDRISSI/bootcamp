import pygame
from utils.ui import draw_text, MILLION_BLUE
import random

def play_snake_game(screen):
    clock = pygame.time.Clock()
    block_size = 20
    snake = [(400, 300)]
    direction = (block_size, 0)
    food = (random.randrange(0, 800, block_size), random.randrange(0, 600, block_size))
    score = 0
    running = True
    while running:
        screen.fill(MILLION_BLUE)
        draw_text(screen, "Snake", 32, (400, 40), color=(255,255,255), center=True, font="freesans")
        pygame.draw.rect(screen, (255,255,255), (650, 20, 130, 40), border_radius=15)
        draw_text(screen, f"Score: {score}", 24, (715, 40), color=MILLION_BLUE, center=True, font="freesans")
        for s in snake:
            pygame.draw.rect(screen, (220,0,0), pygame.Rect(s, (block_size, block_size)))  # Snake in red
        pygame.draw.rect(screen, (0,220,0), pygame.Rect(food, (block_size, block_size)))  # Apple in green

        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and direction != (0, block_size):
                    direction = (0, -block_size)
                elif event.key == pygame.K_DOWN and direction != (0, -block_size):
                    direction = (0, block_size)
                elif event.key == pygame.K_LEFT and direction != (block_size, 0):
                    direction = (-block_size, 0)
                elif event.key == pygame.K_RIGHT and direction != (-block_size, 0):
                    direction = (block_size, 0)
        # Move snake
        new_head = (snake[0][0] + direction[0], snake[0][1] + direction[1])
        if (new_head[0] < 0 or new_head[0] >= 800 or new_head[1] < 0 or new_head[1] >= 600 or new_head in snake):
            running = False
        else:
            snake.insert(0, new_head)
            if new_head == food:
                score += 10
                food = (random.randrange(0, 800, block_size), random.randrange(0, 600, block_size))
            else:
                snake.pop()
        clock.tick(12)
    draw_text(screen, f"Game Over! Score: {score}", 32, (400, 300), color=(255,255,255), center=True, font="freesans")
    pygame.display.flip()
    pygame.time.wait(2000)
    return score
    draw_text(screen, f"Game Over! Score: {score}", 32, (400, 300), color=(255,255,255), center=True, font="freesans")
    pygame.display.flip()
    pygame.time.wait(2000)
    return score
