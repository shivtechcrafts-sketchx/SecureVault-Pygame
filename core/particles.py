import random
import pygame

class Particle:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.reset()

    def reset(self):
        self.x = random.randint(0, self.width)
        self.y = random.randint(0, self.height)
        self.size = random.randint(1, 3)
        self.speed = random.uniform(0.2, 1.2)
        self.alpha = random.randint(80, 220)

    def update(self):
        self.y += self.speed
        if self.y > self.height:
            self.x = random.randint(0, self.width)
            self.y = -10

    def draw(self, screen):
        s = pygame.Surface((self.size * 2, self.size * 2), pygame.SRCALPHA)
        pygame.draw.circle(s, (255, 255, 255, self.alpha), (self.size, self.size), self.size)
        screen.blit(s, (self.x, self.y))


class ParticleSystem:
    def __init__(self, width, height, count=80):
        self.particles = [Particle(width, height) for _ in range(count)]

    def update(self):
        for p in self.particles:
            p.update()

    def draw(self, screen):
        for p in self.particles:
            p.draw(screen)