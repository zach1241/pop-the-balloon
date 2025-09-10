import pygame
import sys
from states.menu import Menu
from states.playing import Playing
from states.gameover import GameOver

pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Balloon Pop Game")
clock = pygame.time.Clock()

state = "MENU"

while True:
    if state == "MENU":
        menu = Menu(screen, clock)
        state = menu.run()
    elif state == "PLAYING":
        playing = Playing(screen, clock)
        state, score = playing.run()
    elif state == "GAMEOVER":
        gameover = GameOver(screen, clock, score)
        state = gameover.run()
    elif state == "EXIT":
        pygame.quit()
        sys.exit()
