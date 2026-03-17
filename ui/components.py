import pygame
from core.config import FONT, WHITE, GRAY

class InputBox:
    def __init__(self, x, y, w, h, password=False):
        self.rect = pygame.Rect(x, y, w, h)
        self.text = ""
        self.active = False
        self.password = password

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            self.active = self.rect.collidepoint(event.pos)

        if event.type == pygame.KEYDOWN and self.active:
            if event.key == pygame.K_BACKSPACE:
                self.text = self.text[:-1]
            elif event.key == pygame.K_TAB:
                pass
            else:
                if len(self.text) < 28 and event.unicode.isprintable():
                    self.text += event.unicode

    def draw(self, screen):
        # Outer glow
        glow = pygame.Surface((self.rect.w + 14, self.rect.h + 14), pygame.SRCALPHA)
        glow_color = (0, 180, 255, 45) if self.active else (255, 255, 255, 12)
        pygame.draw.rect(glow, glow_color, glow.get_rect(), border_radius=14)
        screen.blit(glow, (self.rect.x - 7, self.rect.y - 7))

        # Dark glass background (IMPORTANT FIX)
        box_surface = pygame.Surface((self.rect.w, self.rect.h), pygame.SRCALPHA)
        pygame.draw.rect(box_surface, (15, 25, 45, 210), box_surface.get_rect(), border_radius=12)
        pygame.draw.rect(
            box_surface,
            (0, 200, 255, 200) if self.active else (170, 190, 220, 160),
            box_surface.get_rect(),
            2,
            border_radius=12
        )
        screen.blit(box_surface, self.rect.topleft)

        # Display text
        display_text = "*" * len(self.text) if self.password else self.text

        # Placeholder
        if not self.text and not self.active:
            placeholder = FONT.render("Enter here...", True, (170, 190, 220))
            screen.blit(placeholder, (self.rect.x + 12, self.rect.y + 11))
        else:
            txt_surface = FONT.render(display_text, True, WHITE)
            screen.blit(txt_surface, (self.rect.x + 12, self.rect.y + 11))

        # Cursor
        if self.active:
            cursor_x = self.rect.x + 12 + FONT.size(display_text)[0]
            pygame.draw.line(
                screen,
                WHITE,
                (cursor_x, self.rect.y + 10),
                (cursor_x, self.rect.y + self.rect.h - 10),
                2
            )

    def get_value(self):
        return self.text

    def clear(self):
        self.text = ""


class Button:
    def __init__(self, x, y, w, h, text, image=None):
        self.rect = pygame.Rect(x, y, w, h)
        self.text = text
        self.image = image

    def is_hover(self, mouse_pos):
        return self.rect.collidepoint(mouse_pos)

    def clicked(self, event):
        return event.type == pygame.MOUSEBUTTONDOWN and self.rect.collidepoint(event.pos)

    def draw(self, screen, mouse_pos):
        hover = self.is_hover(mouse_pos)

        if self.image:
            img = pygame.transform.smoothscale(self.image, (self.rect.w, self.rect.h))
            screen.blit(img, self.rect.topleft)

            if hover:
                glow = pygame.Surface((self.rect.w + 12, self.rect.h + 12), pygame.SRCALPHA)
                pygame.draw.rect(glow, (0, 220, 255, 35), glow.get_rect(), border_radius=18)
                screen.blit(glow, (self.rect.x - 6, self.rect.y - 6))
        else:
            color = (0, 150, 255) if hover else (0, 120, 255)
            pygame.draw.rect(screen, color, self.rect, border_radius=10)

        txt = FONT.render(self.text, True, WHITE)
        screen.blit(
            txt,
            (self.rect.centerx - txt.get_width() // 2, self.rect.centery - txt.get_height() // 2)
        )


def draw_label(screen, text, x, y, font, color):
    surf = font.render(text, True, color)
    screen.blit(surf, (x, y))