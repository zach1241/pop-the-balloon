import pygame
import random

class MessageManager:
    def __init__(self):
        self.messages = [
            "Awesome!","Keep it up!","You're on fire!","Fantastic!",
            "Superb!","Incredible!","Wow!","Amazing!","You're unstoppable!","Excellent!"
        ]
        self.rainbow_colors = [(255,0,0),(255,127,0),(255,255,0),(0,255,0),(0,0,255),(75,0,130),(148,0,211)]
        self.font = pygame.font.Font(None, 80)
        self.motivation_message = ""
        self.message_timer = 0
        self.message_scale = 1.0
        self.message_grow = True

    def trigger_message(self):
        self.motivation_message = random.choice(self.messages)
        self.message_timer = 60
        self.message_scale = 1.0
        self.message_grow = True

    def update(self):
        if self.message_timer > 0:
            if self.message_grow:
                self.message_scale += 0.2
                if self.message_scale >= 1.5:
                    self.message_grow = False
            else:
                self.message_scale -= 0.1
                if self.message_scale <= 1.0:
                    self.message_scale = 1.0
            self.message_timer -= 1

    def draw(self, screen):
        if self.message_timer > 0:
            color = random.choice(self.rainbow_colors)
            surf = self.font.render(self.motivation_message, True, color)
            surf = pygame.transform.rotozoom(surf,0,self.message_scale)
            rect = surf.get_rect(center=(400,250))
            screen.blit(surf,rect)
