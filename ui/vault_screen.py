import pygame
from core.config import WIDTH, HEIGHT, FONT, SMALL_FONT, TITLE_FONT, WHITE, RED, GREEN, CYAN, load_image
from core.storage import load_vault, save_vault
from core.utils import now_str
from core.particles import ParticleSystem
from ui.components import InputBox, Button
from screens.states import DASHBOARD

class VaultScreen:
    def __init__(self, manager):
        self.manager = manager

        # Assets
        self.bg = load_image("assets/bg_dashboard.png", alpha=False)
        self.blue_btn = load_image("assets/button_blue.png")
        self.red_btn = load_image("assets/button_red.png")
        self.glass = load_image("assets/glass_card.png")

        # Particles
        self.particles = ParticleSystem(WIDTH, HEIGHT, 50)

        # Inputs
        self.title_box = InputBox(50, 95, 220, 42)
        self.content_box = InputBox(290, 95, 320, 42)
        self.search_box = InputBox(630, 95, 220, 42)

        # Buttons
        self.add_btn = Button(50, 155, 120, 48, "Add", self.blue_btn)
        self.back_btn = Button(190, 155, 120, 48, "Back", self.red_btn)

        # State
        self.message = ""
        self.message_color = GREEN
        self.delete_buttons = []  # store clickable delete buttons every frame

    def handle_event(self, event):
        self.title_box.handle_event(event)
        self.content_box.handle_event(event)
        self.search_box.handle_event(event)

        if self.add_btn.clicked(event):
            self.add_note()

        if self.back_btn.clicked(event):
            self.manager.change_state(DASHBOARD)

        if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
            self.add_note()

        # REAL delete button click handling
        if event.type == pygame.MOUSEBUTTONDOWN:
            for btn_rect, note_id in self.delete_buttons:
                if btn_rect.collidepoint(event.pos):
                    self.delete_note(note_id)
                    break

    def add_note(self):
        title = self.title_box.get_value().strip()
        content = self.content_box.get_value().strip()

        if not title or not content:
            self.message = "Title and content required"
            self.message_color = RED
            return

        vault = load_vault()
        user = self.manager.current_user

        if user not in vault:
            vault[user] = []

        # safer ID generation (prevents duplicate IDs after delete)
        existing_ids = [note["id"] for note in vault[user]]
        next_id = max(existing_ids, default=0) + 1

        vault[user].append({
            "id": next_id,
            "title": title,
            "content": content,
            "created_at": now_str()
        })

        save_vault(vault)

        self.title_box.clear()
        self.content_box.clear()

        self.message = "Entry added successfully"
        self.message_color = GREEN

    def delete_note(self, note_id):
        vault = load_vault()
        user = self.manager.current_user

        if user in vault:
            old_count = len(vault[user])
            vault[user] = [note for note in vault[user] if note["id"] != note_id]

            if len(vault[user]) < old_count:
                save_vault(vault)
                self.message = f"Note #{note_id} deleted"
                self.message_color = RED
            else:
                self.message = "Note not found"
                self.message_color = RED

    def update(self, dt):
        self.particles.update()

    def draw(self, screen):
        # Background
        if self.bg:
            screen.blit(self.bg, (0, 0))
        else:
            screen.fill((8, 12, 25))

        self.particles.draw(screen)

        # Title
        title = TITLE_FONT.render("Secure Vault", True, WHITE)
        screen.blit(title, (40, 20))

        user_text = SMALL_FONT.render(f"User: {self.manager.current_user}", True, CYAN)
        screen.blit(user_text, (WIDTH - 180, 35))

        # Top panel (glass style)
        panel_rect = pygame.Rect(30, 70, WIDTH - 60, 150)
        panel = pygame.Surface((panel_rect.w, panel_rect.h), pygame.SRCALPHA)
        pygame.draw.rect(panel, (255, 255, 255, 20), panel.get_rect(), border_radius=20)
        pygame.draw.rect(panel, (0, 200, 255, 60), panel.get_rect(), 2, border_radius=20)
        screen.blit(panel, panel_rect.topleft)

        # Labels
        screen.blit(SMALL_FONT.render("Title", True, WHITE), (50, 70))
        screen.blit(SMALL_FONT.render("Content", True, WHITE), (290, 70))
        screen.blit(SMALL_FONT.render("Search", True, WHITE), (630, 70))

        # Inputs
        self.title_box.draw(screen)
        self.content_box.draw(screen)
        self.search_box.draw(screen)

        # Buttons
        mouse_pos = pygame.mouse.get_pos()
        self.add_btn.draw(screen, mouse_pos)
        self.back_btn.draw(screen, mouse_pos)

        # Load notes
        vault = load_vault()
        user_notes = vault.get(self.manager.current_user, [])

        # Search filter
        query = self.search_box.get_value().lower().strip()
        if query:
            filtered_notes = [
                note for note in user_notes
                if query in note["title"].lower() or query in note["content"].lower()
            ]
        else:
            filtered_notes = user_notes

        # Reset delete buttons every frame
        self.delete_buttons = []

        # Notes list area
        list_y = 245
        max_visible = 5  # clean layout
        visible_notes = filtered_notes[:max_visible]

        if not visible_notes:
            empty_text = FONT.render("No vault entries found.", True, WHITE)
            screen.blit(empty_text, (50, list_y))
        else:
            for i, note in enumerate(visible_notes):
                card_y = list_y + i * 68

                # Card
                card_rect = pygame.Rect(40, card_y, WIDTH - 80, 55)
                card_surf = pygame.Surface((card_rect.w, card_rect.h), pygame.SRCALPHA)
                pygame.draw.rect(card_surf, (255, 255, 255, 18), card_surf.get_rect(), border_radius=14)
                pygame.draw.rect(card_surf, (0, 180, 255, 50), card_surf.get_rect(), 1, border_radius=14)
                screen.blit(card_surf, card_rect.topleft)

                # Text (truncate long content)
                title_text = note["title"][:18]
                content_text = note["content"][:28]
                time_text = note["created_at"]

                note_line = f"#{note['id']} | {title_text} | {content_text} | {time_text}"
                text_surface = SMALL_FONT.render(note_line, True, WHITE)
                screen.blit(text_surface, (55, card_y + 18))

                # Delete button
                delete_rect = pygame.Rect(WIDTH - 145, card_y + 10, 85, 34)
                self.delete_buttons.append((delete_rect, note["id"]))

                delete_surf = pygame.Surface((delete_rect.w, delete_rect.h), pygame.SRCALPHA)
                hover = delete_rect.collidepoint(mouse_pos)

                if hover:
                    pygame.draw.rect(delete_surf, (255, 60, 60, 220), delete_surf.get_rect(), border_radius=10)
                else:
                    pygame.draw.rect(delete_surf, (220, 50, 50, 180), delete_surf.get_rect(), border_radius=10)

                screen.blit(delete_surf, delete_rect.topleft)

                del_text = SMALL_FONT.render("Delete", True, WHITE)
                screen.blit(
                    del_text,
                    (
                        delete_rect.centerx - del_text.get_width() // 2,
                        delete_rect.centery - del_text.get_height() // 2
                    )
                )

        # Footer message
        if self.message:
            msg = FONT.render(self.message, True, self.message_color)
            screen.blit(msg, (40, HEIGHT - 35))