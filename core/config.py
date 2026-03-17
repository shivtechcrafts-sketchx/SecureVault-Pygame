import pygame
import os

WIDTH, HEIGHT = 900, 600
FPS = 60
TITLE = "SecureVault Pygame"

# Colors
WHITE = (255, 255, 255)
BLACK = (15, 15, 20)
GRAY = (180, 180, 180)
LIGHT_GRAY = (220, 220, 220)
DARK = (35, 40, 55)
BLUE = (0, 120, 255)
LIGHT_BLUE = (0, 170, 255)
GREEN = (0, 220, 120)
RED = (220, 60, 60)
CYAN = (0, 220, 255)

pygame.font.init()
FONT = pygame.font.Font(None, 32)
SMALL_FONT = pygame.font.Font(None, 24)
TITLE_FONT = pygame.font.Font(None, 54)
BIG_FONT = pygame.font.Font(None, 42)

def load_image(path, alpha=True):
    if os.path.exists(path):
        img = pygame.image.load(path)
        return img.convert_alpha() if alpha else img.convert()
    return None