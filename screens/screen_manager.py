from screens.states import LOGIN, REGISTER, DASHBOARD, VAULT
from ui.login_screen import LoginScreen
from ui.register_screen import RegisterScreen
from ui.dashboard_screen import DashboardScreen
from ui.vault_screen import VaultScreen

class ScreenManager:
    def __init__(self, screen):
        self.screen = screen
        self.current_user = None

        self.screens = {
            LOGIN: LoginScreen(self),
            REGISTER: RegisterScreen(self),
            DASHBOARD: DashboardScreen(self),
            VAULT: VaultScreen(self),
        }

        self.state = LOGIN

    def change_state(self, new_state):
        self.state = new_state

    def handle_event(self, event):
        self.screens[self.state].handle_event(event)

    def update(self, dt):
        self.screens[self.state].update(dt)

    def draw(self):
        self.screens[self.state].draw(self.screen)