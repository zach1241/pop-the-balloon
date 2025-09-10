import pygame
import random

class ParticleManager:
    def __init__(self):
        self.particles = []

    def create_pop(self, pos):
        for _ in range(10):
            x,y = pos
            self.particles.append([x, y, random.uniform(-2,2), random.uniform(-2,2), 20])

    def update(self):
        for p in self.particles[:]:
            p[0] += p[2]
            p[1] += p[3]
            p[4] -= 1
            if p[4] <= 0:
                self.particles.remove(p)

    def draw(self, screen):
        for p in self.particles:
            pygame.draw.circle(screen,(255,255,255),(int(p[0]),int(p[1])),3)
