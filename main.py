import pygame
from utils.ui import draw_text, draw_button, get_clicked_button, MILLION_BLUE, GOLD, get_hovered_button, LIGHT_BLUE
from utils.scoreboard import Scoreboard
from games.guessing import play_guessing_game
from games.quiz import play_quiz_game
from games.memory import play_memory_game
from games.snake import play_snake_game

pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Tarkiz App")
scoreboard = Scoreboard()

def draw_gradient(surface, color1, color2):
    for y in range(surface.get_height()):
        ratio = y / surface.get_height()
        r = int(color1[0] * (1 - ratio) + color2[0] * ratio)
        g = int(color1[1] * (1 - ratio) + color2[1] * ratio)
        b = int(color1[2] * (1 - ratio) + color2[2] * ratio)
        pygame.draw.line(surface, (r, g, b), (0, y), (surface.get_width(), y))

def show_about():
    running = True
    while running:
        draw_gradient(screen, MILLION_BLUE, (30, 60, 150))
        draw_text(screen, "À propos de Tarkiz App", 44, (400, 80), color=GOLD, center=True, font="arial")
        draw_text(screen, "Développé avec Python & Pygame", 28, (400, 160), color=(255,255,255), center=True, font="arial")
        draw_text(screen, "Auteur : Khafou Nazha", 24, (400, 220), color=GOLD, center=True, font="arial")
        btn = draw_button(screen, "Retour", (350, 500), (100, 40), color=GOLD, radius=20)
        draw_text(screen, "by NEZHA", 20, (400, 570), color=(255,255,255), center=True, font="arial")
        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if btn.collidepoint(event.pos):
                    running = False

def animate_intro():
    for i in range(0, 255, 10):
        draw_gradient(screen, (0, 0, i), (30, 60, 150))
        draw_text(screen, "Tarkiz App", 60, (400, 300), color=GOLD, center=True, font="arial")
        draw_text(screen, "by NEZHA", 20, (400, 570), color=(255,255,255), center=True, font="arial")
        pygame.display.flip()
        pygame.time.wait(20)

def main_menu():
    clock = pygame.time.Clock()
    animate_intro()
    running = True
    while running:
        draw_gradient(screen, MILLION_BLUE, (30, 60, 150))
        draw_text(screen, "Tarkiz App", 60, (400, 60), color=GOLD, center=True, font="arial")
        pygame.draw.rect(screen, GOLD, (650, 20, 130, 40), border_radius=15)
        draw_text(screen, f"Score: {scoreboard.total_score}", 28, (715, 40), color=MILLION_BLUE, center=True, font="arial")
        btns = [
            draw_button(screen, "1. Guessing Game", (300, 140), (200, 50), color=GOLD, radius=25),
            draw_button(screen, "2. Quiz", (300, 210), (200, 50), color=GOLD, radius=25),
            draw_button(screen, "3. Memory", (300, 280), (200, 50), color=GOLD, radius=25),
            draw_button(screen, "4. Snake", (300, 350), (200, 50), color=GOLD, radius=25),
            draw_button(screen, "À propos", (300, 420), (200, 40), color=LIGHT_BLUE, radius=20),
            draw_button(screen, "Quitter", (300, 480), (200, 40), color=GOLD, radius=20)
        ]
        hovered = get_hovered_button(btns, pygame.mouse.get_pos())
        if hovered is not None:
            pygame.draw.rect(screen, LIGHT_BLUE, btns[hovered], border_radius=btns[hovered].height//2, width=4)
        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    scoreboard.add_score(play_guessing_game(screen))
                elif event.key == pygame.K_2:
                    scoreboard.add_score(play_quiz_game(screen))
                elif event.key == pygame.K_3:
                    scoreboard.add_score(play_memory_game(screen))
                elif event.key == pygame.K_4:
                    scoreboard.add_score(play_snake_game(screen))
                elif event.key == pygame.K_q:
                    running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                idx = get_clicked_button(btns, event.pos)
                if idx == 0:
                    scoreboard.add_score(play_guessing_game(screen))
                elif idx == 1:
                    scoreboard.add_score(play_quiz_game(screen))
                elif idx == 2:
                    scoreboard.add_score(play_memory_game(screen))
                elif idx == 3:
                    scoreboard.add_score(play_snake_game(screen))
                elif idx == 4:
                    show_about()
                elif idx == 5:
                    running = False
        clock.tick(60)
    pygame.quit()

if __name__ == "__main__":
    main_menu()
