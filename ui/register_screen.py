import pygame
from core.config import WIDTH, HEIGHT, FONT, TITLE_FONT, WHITE, RED, GREEN, load_image
from core.auth import register_user
from core.particles import ParticleSystem
from ui.components import InputBox, Button, draw_label
from screens.states import LOGIN

class RegisterScreen:
    def __init__(self, manager):
        self.manager = manager

        self.bg = load_image("assets/bg_login.png", alpha=False)
        self.logo = load_image("assets/logo.png")
        self.glass = load_image("assets/glass_card.png")
        self.blue_btn = load_image("assets/button_blue.png")
        self.red_btn = load_image("assets/button_red.png")

        self.particles = ParticleSystem(WIDTH, HEIGHT, 45)

        self.username_box = InputBox(WIDTH//2 - 160, 235, 320, 50)
        self.password_box = InputBox(WIDTH//2 - 160, 320, 320, 50, password=True)

        self.create_btn = Button(WIDTH//2 - 160, 400, 145, 52, "Create", self.blue_btn)
        self.back_btn = Button(WIDTH//2 + 15, 400, 145, 52, "Back", self.red_btn)

        self.message = ""
        self.message_color = RED

    def handle_event(self, event):
        self.username_box.handle_event(event)
        self.password_box.handle_event(event)

        if self.create_btn.clicked(event):
            self.try_register()

        if self.back_btn.clicked(event):
            self.manager.change_state(LOGIN)

        if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
            self.try_register()

    def try_register(self):
        username = self.username_box.get_value().strip()
        password = self.password_box.get_value().strip()

        success, msg = register_user(username, password)
        self.message = msg
        self.message_color = GREEN if success else RED

        if success:
            self.username_box.clear()
            self.password_box.clear()

    def update(self, dt):
        self.particles.update()

    def draw(self, screen):
        if self.bg:
            screen.blit(self.bg, (0, 0))
        else:
            screen.fill((8, 18, 35))

        self.particles.draw(screen)

        if self.glass:
            glass = pygame.transform.smoothscale(self.glass, (560, 430))
            screen.blit(glass, (WIDTH//2 - 280, 85))
        else:
            panel = pygame.Surface((560, 430), pygame.SRCALPHA)
            pygame.draw.rect(panel, (10, 25, 45, 180), panel.get_rect(), border_radius=24)
            pygame.draw.rect(panel, (0, 200, 255, 80), panel.get_rect(), 2, border_radius=24)
            screen.blit(panel, (WIDTH//2 - 280, 85))

        if self.logo:
            logo = pygame.transform.smoothscale(self.logo, (300, 70))
            screen.blit(logo, (WIDTH//2 - 150, 115))
        else:
            title = TITLE_FONT.render("Create Account", True, WHITE)
            screen.blit(title, (WIDTH//2 - title.get_width()//2, 120))

        draw_label(screen, "New Username", WIDTH//2 - 160, 205, FONT, WHITE)
        draw_label(screen, "New Password", WIDTH//2 - 160, 290, FONT, WHITE)

        self.username_box.draw(screen)
        self.password_box.draw(screen)

        mouse_pos = pygame.mouse.get_pos()
        self.create_btn.draw(screen, mouse_pos)
        self.back_btn.draw(screen, mouse_pos)

        if self.message:
            msg = FONT.render(self.message, True, self.message_color)
            screen.blit(msg, (WIDTH//2 - msg.get_width()//2, 470))