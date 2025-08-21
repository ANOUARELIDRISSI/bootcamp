import pygame
from utils.ui import draw_text, MILLION_BLUE, LIGHT_BLUE, GOLD
import random

CARD_SIZE = (80, 80)
# Décale la grille vers le bas (y*120+180 au lieu de y*120+120)
GRID_POS = [(x*100+160, y*120+180) for y in range(2) for x in range(5)]

def play_memory_game(screen):
    values = list(range(1, 6)) * 2
    random.shuffle(values)
    revealed = [False]*10
    matched = [False]*10
    first = None
    score = 0
    moves = 0
    running = True
    while running:
        screen.fill(MILLION_BLUE)
        pygame.draw.rect(screen, GOLD, (650, 20, 130, 40), border_radius=15)
        draw_text(screen, f"Score: {score}", 24, (715, 40), color=MILLION_BLUE, center=True, font="freesans")
        draw_text(screen, "Memory - Trouve les paires", 32, (400, 90), color=GOLD, center=True, font="freesans")  # Décalé de 60 à 90
        draw_text(screen, f"Coups: {moves}", 22, (120, 40), color=GOLD, font="freesans")
        for i, pos in enumerate(GRID_POS):
            rect = pygame.Rect(pos, CARD_SIZE)
            if matched[i]:
                pygame.draw.rect(screen, (200,200,200), rect, border_radius=18)
                draw_text(screen, str(values[i]), 36, rect.center, color=(120,120,120), center=True, font="freesans")
            elif revealed[i]:
                pygame.draw.rect(screen, GOLD, rect, border_radius=18)
                draw_text(screen, str(values[i]), 36, rect.center, color=MILLION_BLUE, center=True, font="freesans")
            else:
                pygame.draw.rect(screen, LIGHT_BLUE, rect, border_radius=18)
            pygame.draw.rect(screen, GOLD, rect, 2, border_radius=18)
        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                for i, pos in enumerate(GRID_POS):
                    rect = pygame.Rect(pos, CARD_SIZE)
                    if rect.collidepoint(event.pos) and not revealed[i] and not matched[i]:
                        revealed[i] = True
                        if first is None:
                            first = i
                        else:
                            moves += 1
                            screen.fill(MILLION_BLUE)
                            for j, p in enumerate(GRID_POS):
                                r = pygame.Rect(p, CARD_SIZE)
                                if matched[j]:
                                    pygame.draw.rect(screen, (200,200,200), r, border_radius=18)
                                    draw_text(screen, str(values[j]), 36, r.center, color=(120,120,120), center=True, font="freesans")
                                elif revealed[j]:
                                    pygame.draw.rect(screen, GOLD, r, border_radius=18)
                                    draw_text(screen, str(values[j]), 36, r.center, color=MILLION_BLUE, center=True, font="freesans")
                                else:
                                    pygame.draw.rect(screen, LIGHT_BLUE, r, border_radius=18)
                                pygame.draw.rect(screen, GOLD, r, 2, border_radius=18)
                            pygame.display.flip()
                            pygame.time.wait(700)
                            if values[first] == values[i]:
                                matched[first] = matched[i] = True
                                score += 10
                            else:
                                revealed[first] = revealed[i] = False
                            first = None
        if all(matched):
            screen.fill(MILLION_BLUE)
            draw_text(screen, "Bravo ! Toutes les paires trouvées.", 32, (400, 220), color=GOLD, center=True, font="freesans")
            draw_text(screen, f"Score: {score}", 28, (400, 270), color=GOLD, center=True, font="freesans")
            draw_text(screen, f"Coups joués: {moves}", 24, (400, 320), color=(255,255,255), center=True, font="freesans")
            btn_replay = pygame.Rect(250, 400, 120, 50)
            btn_quit = pygame.Rect(430, 400, 120, 50)
            pygame.draw.rect(screen, GOLD, btn_replay, border_radius=20)
            pygame.draw.rect(screen, (220,0,0), btn_quit, border_radius=20)
            draw_text(screen, "Rejouer", 24, btn_replay.center, color=MILLION_BLUE, center=True, font="freesans")
            draw_text(screen, "Quitter", 24, btn_quit.center, color=(255,255,255), center=True, font="freesans")
            pygame.display.flip()
            waiting = True
            while waiting:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        return score
                    elif event.type == pygame.MOUSEBUTTONDOWN:
                        if btn_replay.collidepoint(event.pos):
                            # relance une partie
                            return play_memory_game(screen)
                        elif btn_quit.collidepoint(event.pos):
                            return score
    return score
