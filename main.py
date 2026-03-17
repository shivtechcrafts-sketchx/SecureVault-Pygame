import pygame
from core.config import WIDTH, HEIGHT, FPS, TITLE, load_image
from screens.screen_manager import ScreenManager

def main():
    pygame.init()

    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption(TITLE)

    icon = load_image("assets/icon.png")
    if icon:
        pygame.display.set_icon(icon)

    clock = pygame.time.Clock()
    manager = ScreenManager(screen)

    running = True
    while running:
        dt = clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            manager.handle_event(event)

        manager.update(dt)
        manager.draw()
        pygame.display.flip()

    pygame.quit()

if __name__ == "__main__":
    main()