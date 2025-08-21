import pygame

MILLION_BLUE = (10, 30, 80)
GOLD = (255, 215, 0)
LIGHT_BLUE = (80, 180, 255)
ORANGE = GOLD  # Pour compatibilité

def draw_text(surface, text, size, pos, color=(255,255,255), center=False, font="freesans"):
    font_obj = pygame.font.SysFont(font, size, bold=True)
    txt = font_obj.render(text, True, color)
    rect = txt.get_rect()
    if center:
        rect.center = pos
    else:
        rect.topleft = pos
    surface.blit(txt, rect)

def draw_button(surface, text, pos, size, color=GOLD, text_color=MILLION_BLUE, radius=20):
    rect = pygame.Rect(pos, size)
    pygame.draw.rect(surface, color, rect, border_radius=radius)
    draw_text(surface, text, 24, rect.center, text_color, center=True, font="freesans")
    return rect

def get_clicked_button(buttons, mouse_pos):
    for idx, rect in enumerate(buttons):
        if rect.collidepoint(mouse_pos):
            return idx
    return None

def get_hovered_button(buttons, mouse_pos):
    for idx, rect in enumerate(buttons):
        if rect.collidepoint(mouse_pos):
            return idx
    return None
