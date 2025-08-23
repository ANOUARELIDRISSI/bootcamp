import pygame
from utils.ui import draw_text, draw_button, get_clicked_button, MILLION_BLUE, GOLD
from data.questions import QUESTIONS
import random, time

def play_quiz_game(screen):
    score = 0
    num_questions = min(10, len(QUESTIONS))
    questions = random.sample(QUESTIONS, num_questions)
    for q in questions:
        answered = False
        feedback = ""
        start_time = time.time()
        while not answered and time.time() - start_time < 60:
            screen.fill(MILLION_BLUE)
            draw_text(screen, q['question'], 28, (400, 80), color=(255,255,255), center=True, font="freesans")
            chrono = int(60 - (time.time() - start_time))
            draw_text(screen, f"Temps restant: {chrono}s", 24, (400, 130), color=GOLD, center=True, font="freesans")
            draw_text(screen, f"Score: {score}", 24, (700, 30), color=GOLD, font="freesans")
            btns = []
            for i, ans in enumerate(q['answers']):
                btns.append(draw_button(screen, f"{i+1}. {ans}", (200, 180 + i*70), (400, 50), color=GOLD, text_color=MILLION_BLUE, radius=25))
            if feedback:
                draw_text(screen, feedback, 28, (400, 500), color=GOLD if feedback == "Bonne réponse !" else (255,80,80), center=True, font="freesans")
            pygame.display.flip()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return score
                elif event.type == pygame.KEYDOWN:
                    if event.unicode.isdigit():
                        idx = int(event.unicode) - 1
                        if idx == q['correct']:
                            score += 5
                            feedback = "Bonne réponse !"
                        else:
                            feedback = "Mauvaise réponse !"
                        answered = True
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    idx = get_clicked_button(btns, event.pos)
                    if idx is not None:
                        if idx == q['correct']:
                            score += 5
                            feedback = "Bonne réponse !"
                        else:
                            feedback = "Mauvaise réponse !"
                        answered = True
        # Affiche le feedback pendant 1 seconde
        screen.fill(MILLION_BLUE)
        draw_text(screen, q['question'], 28, (400, 80), color=(255,255,255), center=True, font="freesans")
        draw_text(screen, feedback, 32, (400, 300), color=GOLD if feedback == "Bonne réponse !" else (255,80,80), center=True, font="freesans")
        draw_text(screen, f"Score: {score}", 24, (700, 30), color=GOLD, font="freesans")
        pygame.display.flip()
        pygame.time.wait(1000)
    screen.fill(MILLION_BLUE)
    draw_text(screen, f"Score Quiz: {score}", 40, (400, 300), color=GOLD, center=True, font="freesans")
    pygame.display.flip()
    pygame.time.wait(2000)
    return score
