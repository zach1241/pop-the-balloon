import pygame

class ScoreManager:
    def __init__(self):
        self.current = 0
        self.display_score = 0
        self.font = pygame.font.Font(None, 30)

    def add(self, points):
        self.current += points

    def draw(self, screen):
        if self.display_score < self.current:
            self.display_score += 1
        text = self.font.render(f"Score: {self.display_score}", True, (255,255,255))
        screen.blit(text, (10,10))
