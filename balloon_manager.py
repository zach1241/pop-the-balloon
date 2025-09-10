import pygame
import random
from balloon import Balloon

class BalloonManager:
    def __init__(self):
        self.balloons = []
        self.spawn_timer = 0
        self.possible_colors = ["red","blue","green","yellow","purple"]
        self.target_color = random.choice(self.possible_colors)
        self.balloons_per_spawn = 1
        self.base_speed = 2  # Added base_speed for scaling

    def update(self, score):
        self.spawn_timer += 1
        spawn_interval = max(50 - int(score/100), 20)
        if self.spawn_timer > spawn_interval:
            for _ in range(self.balloons_per_spawn):
                x = random.randint(50,750)
                color = random.choice(self.possible_colors)
                speed = self.base_speed + int(score/100)
                self.balloons.append(Balloon(x,600,color,speed))
            self.spawn_timer = 0

        for b in self.balloons[:]:
            b.update()
            if b.rect.bottom < 0:
                self.balloons.remove(b)

    def draw(self, screen):
        for b in self.balloons:
            b.draw(screen)

    def check_click(self, pos):
        # Check from topmost to bottommost so overlapping balloons work
        for b in reversed(self.balloons):
            if b.rect.collidepoint(pos):
                return b
        return None

    def pop_balloon(self, balloon):
        if balloon in self.balloons:
            self.balloons.remove(balloon)
            # Optionally update target color after popping
            self.target_color = random.choice(self.possible_colors)

    def handle_wrong_click(self, balloon, screen, clock, score):
        # Gentle game over logic
        pygame.mixer.music.stop()
        return "GAMEOVER", score.current
