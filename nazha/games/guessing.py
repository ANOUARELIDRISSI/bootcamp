import pygame, random, time
from utils.ui import draw_text, draw_button, get_clicked_button, MILLION_BLUE, GOLD

YELLOW = (255, 255, 0)
ORANGE = (255, 140, 0)
RED = (220, 0, 0)

def play_guessing_game(screen):
    score = 0
    running = True
    while running:
        number = random.randint(1, 10)
        attempts = 3
        guess = None
        feedback = ""
        highlight_idx = None
        highlight_color = None
        start_time = time.time()
        finished = False
        while attempts > 0 and time.time() - start_time < 60 and guess != number:
            screen.fill(MILLION_BLUE)
            draw_text(screen, "Guessing Game", 36, (400, 80), color=GOLD, center=True, font="freesans")
            draw_text(screen, f"Devinez le nombre (1-10)", 28, (400, 140), color=(255,255,255), center=True, font="freesans")
            draw_text(screen, f"Essais restants: {attempts}", 24, (400, 200), color=GOLD, center=True, font="freesans")
            draw_text(screen, f"Temps restant: {int(60 - (time.time() - start_time))}", 24, (400, 240), color=GOLD, center=True, font="freesans")
            draw_text(screen, feedback, 28, (400, 300), color=(255,255,255), center=True, font="freesans")
            buttons = []
            for i in range(1, 11):
                color = GOLD
                if highlight_idx == i - 1:
                    color = highlight_color
                buttons.append(draw_button(screen, str(i), (100 + i*60, 400), (50, 50), color=color, text_color=MILLION_BLUE, radius=20))
            pygame.display.flip()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return score
                elif event.type == pygame.KEYDOWN:
                    if event.unicode.isdigit():
                        guess = int(event.unicode)
                        highlight_idx = guess - 1
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    idx = get_clicked_button(buttons, event.pos)
                    if idx is not None:
                        guess = idx + 1
                        highlight_idx = idx
            if guess:
                if guess == number:
                    feedback = "Bravo !"
                    score += 10
                    highlight_color = YELLOW
                    finished = True
                    break
                elif abs(guess - number) <= 2:
                    feedback = "Close"
                    highlight_color = YELLOW
                elif abs(guess - number) <= 3:
                    feedback = "Near"
                    highlight_color = ORANGE
                else:
                    feedback = "Far"
                    highlight_color = RED
                attempts -= 1
                # Affiche le bouton coloré pendant 1 seconde
                screen.fill(MILLION_BLUE)
                draw_text(screen, "Guessing Game", 36, (400, 80), color=GOLD, center=True, font="freesans")
                draw_text(screen, f"Devinez le nombre (1-10)", 28, (400, 140), color=(255,255,255), center=True, font="freesans")
                draw_text(screen, f"Essais restants: {attempts}", 24, (400, 200), color=GOLD, center=True, font="freesans")
                draw_text(screen, f"Temps restant: {int(60 - (time.time() - start_time))}", 24, (400, 240), color=GOLD, center=True, font="freesans")
                draw_text(screen, feedback, 28, (400, 300), color=(255,255,255), center=True, font="freesans")
                for i in range(1, 11):
                    color = GOLD
                    if highlight_idx == i - 1:
                        color = highlight_color
                    draw_button(screen, str(i), (100 + i*60, 400), (50, 50), color=color, text_color=MILLION_BLUE, radius=20)
                pygame.display.flip()
                pygame.time.wait(1000)
                guess = None
                highlight_idx = None
                highlight_color = None
        if not finished:
            feedback = f"Le nombre était {number}"
            screen.fill(MILLION_BLUE)
            draw_text(screen, feedback, 28, (400, 300), color=GOLD, center=True, font="freesans")
            pygame.display.flip()
            pygame.time.wait(3000)
            # Demande si on veut rejouer
            asking = True
            while asking:
                screen.fill(MILLION_BLUE)
                draw_text(screen, feedback, 28, (400, 220), color=GOLD, center=True, font="freesans")
                draw_text(screen, "Voulez-vous réessayer ?", 28, (400, 300), color=(255,255,255), center=True, font="freesans")
                btn_yes = draw_button(screen, "Oui", (250, 380), (100, 50), color=YELLOW, text_color=MILLION_BLUE, radius=20)
                btn_no = draw_button(screen, "Non", (450, 380), (100, 50), color=RED, text_color=(255,255,255), radius=20)
                pygame.display.flip()
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        return score
                    elif event.type == pygame.MOUSEBUTTONDOWN:
                        if btn_yes.collidepoint(event.pos):
                            asking = False
                            running = True
                        elif btn_no.collidepoint(event.pos):
                            asking = False
                            running = False
    return score
