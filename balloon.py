import pygame
import random

class Balloon:
    images = {}

    def __init__(self, x, y, color, speed):
        self.color = color
        self.x = x
        self.y = y
        self.speed = speed

        if color not in Balloon.images:
            Balloon.images[color] = pygame.image.load(f"assets/balloons/{color}.png").convert_alpha()
        self.image = Balloon.images[color]
        self.rect = self.image.get_rect(center=(self.x, self.y))

    def update(self):
        self.y -= self.speed
        self.rect.center = (self.x, self.y)

    def draw(self, screen):
        screen.blit(self.image, self.rect)

    def pop(self, particles):
        # spawn white confetti-like particles
        for _ in range(15):
            particles.append([
                self.x, self.y, 
                random.choice([-2, -1, 1, 2]), 
                random.randint(-3, -1), 
                20
            ])
