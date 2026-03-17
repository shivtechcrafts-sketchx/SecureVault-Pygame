import pygame
from core.config import WIDTH, HEIGHT, FONT, TITLE_FONT, WHITE, load_image
from core.particles import ParticleSystem
from ui.components import Button
from screens.states import LOGIN, VAULT

class DashboardScreen:
    def __init__(self, manager):
        self.manager = manager

        self.bg = load_image("assets/bg_dashboard.png", alpha=False)
        self.blue_btn = load_image("assets/button_blue.png")
        self.red_btn = load_image("assets/button_red.png")

        self.particles = ParticleSystem(WIDTH, HEIGHT, 70)

        self.vault_btn = Button(WIDTH//2 - 140, 260, 280, 60, "Open Vault", self.blue_btn)
        self.logout_btn = Button(WIDTH//2 - 140, 340, 280, 60, "Logout", self.red_btn)

    def handle_event(self, event):
        if self.vault_btn.clicked(event):
            self.manager.change_state(VAULT)

        if self.logout_btn.clicked(event):
            self.manager.current_user = None
            self.manager.change_state(LOGIN)

    def update(self, dt):
        self.particles.update()

    def draw(self, screen):
        if self.bg:
            screen.blit(self.bg, (0, 0))
        else:
            screen.fill((8, 12, 25))

        self.particles.draw(screen)

        title = TITLE_FONT.render("Dashboard", True, WHITE)
        screen.blit(title, (WIDTH//2 - title.get_width()//2, 120))

        welcome = FONT.render(f"Welcome, {self.manager.current_user}", True, WHITE)
        screen.blit(welcome, (WIDTH//2 - welcome.get_width()//2, 190))

        mouse_pos = pygame.mouse.get_pos()
        self.vault_btn.draw(screen, mouse_pos)
        self.logout_btn.draw(screen, mouse_pos)