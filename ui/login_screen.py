import pygame
from core.config import WIDTH, HEIGHT, FONT, TITLE_FONT, WHITE, RED, GREEN, load_image
from core.auth import login_user
from core.particles import ParticleSystem
from ui.components import InputBox, Button, draw_label
from screens.states import REGISTER, DASHBOARD

class LoginScreen:
    def __init__(self, manager):
        self.manager = manager

        self.bg = load_image("assets/bg_login.png", alpha=False)
        self.logo = load_image("assets/logo.png")
        self.glass = load_image("assets/glass_card.png")
        self.blue_btn = load_image("assets/button_blue.png")

        self.particles = ParticleSystem(WIDTH, HEIGHT, 45)

        self.username_box = InputBox(WIDTH//2 - 160, 235, 320, 50)
        self.password_box = InputBox(WIDTH//2 - 160, 320, 320, 50, password=True)

        self.login_btn = Button(WIDTH//2 - 160, 400, 145, 52, "Login", self.blue_btn)
        self.register_btn = Button(WIDTH//2 + 15, 400, 145, 52, "Register", self.blue_btn)

        self.message = ""
        self.message_color = RED

    def handle_event(self, event):
        self.username_box.handle_event(event)
        self.password_box.handle_event(event)

        if self.login_btn.clicked(event):
            self.try_login()

        if self.register_btn.clicked(event):
            self.manager.change_state(REGISTER)

        if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
            self.try_login()

    def try_login(self):
        username = self.username_box.get_value().strip()
        password = self.password_box.get_value().strip()

        success, msg = login_user(username, password)
        self.message = msg
        self.message_color = GREEN if success else RED

        if success:
            self.manager.current_user = username
            self.username_box.clear()
            self.password_box.clear()
            self.manager.change_state(DASHBOARD)

    def update(self, dt):
        self.particles.update()

    def draw(self, screen):
        if self.bg:
            screen.blit(self.bg, (0, 0))
        else:
            screen.fill((8, 18, 35))

        self.particles.draw(screen)

        # Glass card
        if self.glass:
            glass = pygame.transform.smoothscale(self.glass, (560, 430))
            screen.blit(glass, (WIDTH//2 - 280, 85))
        else:
            panel = pygame.Surface((560, 430), pygame.SRCALPHA)
            pygame.draw.rect(panel, (10, 25, 45, 180), panel.get_rect(), border_radius=24)
            pygame.draw.rect(panel, (0, 200, 255, 80), panel.get_rect(), 2, border_radius=24)
            screen.blit(panel, (WIDTH//2 - 280, 85))

        # Logo
        if self.logo:
            logo = pygame.transform.smoothscale(self.logo, (300, 70))
            screen.blit(logo, (WIDTH//2 - 150, 115))
        else:
            title = TITLE_FONT.render("SecureVault", True, WHITE)
            screen.blit(title, (WIDTH//2 - title.get_width()//2, 120))

        # Labels
        draw_label(screen, "Username", WIDTH//2 - 160, 205, FONT, WHITE)
        draw_label(screen, "Password", WIDTH//2 - 160, 290, FONT, WHITE)

        # Inputs
        self.username_box.draw(screen)
        self.password_box.draw(screen)

        # Buttons
        mouse_pos = pygame.mouse.get_pos()
        self.login_btn.draw(screen, mouse_pos)
        self.register_btn.draw(screen, mouse_pos)

        # Message
        if self.message:
            msg = FONT.render(self.message, True, self.message_color)
            screen.blit(msg, (WIDTH//2 - msg.get_width()//2, 470))