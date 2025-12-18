import pygame

pygame.init()

WIDTH, HEIGHT = 1100, 750
SIDE_PAD = 30
TOP_PAD = 230

FONT_NAME = pygame.font.match_font('arial') or pygame.font.match_font('helvetica')
UI_FONT = pygame.font.Font(FONT_NAME, 13)
TITLE_FONT = pygame.font.Font(FONT_NAME, 22)
BOLD_FONT = pygame.font.Font(FONT_NAME, 16)
BOLD_FONT.set_bold(True)
TIMER_FONT = pygame.font.Font(FONT_NAME, 20)

N = 100
MIN_VAL = 5
MAX_VAL = 100

THEME_DARK = {
    'BG': (30, 30, 35),
    'PANEL': (45, 45, 50),
    'TEXT_MAIN': (240, 240, 240),
    'TEXT_SEC': (170, 170, 170),
    'BTN_BG': (70, 70, 80),
    'BTN_BORDER': (80, 80, 90),
    'BTN_HOVER': (90, 90, 100),
    'BTN_ACTIVE': (100, 200, 255),
    'BTN_TEXT_ACTIVE': (30, 30, 35),
    'SLIDER_BG': (60, 60, 60),
    'SLIDER_FILL': (100, 200, 255),
    'SLIDER_KNOB': (255, 255, 255),
    'LINE': (60, 60, 65),
    'COL_GRADIENT': [(100, 200, 255), (80, 180, 230), (60, 160, 210)],
    'COL_COMPARE': (255, 80, 80),
    'COL_SWAP': (50, 220, 100),
    'COL_SORTED': (0, 180, 90),
    'COL_AUX': (255, 215, 0),
    'COL_DEFAULT': (100, 200, 255)
}

THEME_LIGHT = {
    'BG': (245, 245, 250),
    'PANEL': (230, 230, 235),
    'TEXT_MAIN': (20, 20, 25),
    'TEXT_SEC': (80, 80, 90),
    'BTN_BG': (220, 220, 225),
    'BTN_BORDER': (180, 180, 190),
    'BTN_HOVER': (200, 200, 210),
    'BTN_ACTIVE': (0, 120, 215),
    'BTN_TEXT_ACTIVE': (255, 255, 255),
    'SLIDER_BG': (200, 200, 210),
    'SLIDER_FILL': (0, 120, 215),
    'SLIDER_KNOB': (50, 50, 60),
    'LINE': (200, 200, 210),
    'COL_GRADIENT': [(60, 140, 220), (50, 120, 200), (40, 100, 180)],
    'COL_COMPARE': (220, 50, 50),
    'COL_SWAP': (40, 180, 60),
    'COL_SORTED': (0, 140, 70),
    'COL_AUX': (230, 180, 0),
    'COL_DEFAULT': (0, 100, 200)
}

COLORS = THEME_DARK

def switch_theme(is_dark):
    global COLORS
    COLORS = THEME_DARK if is_dark else THEME_LIGHT