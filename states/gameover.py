import pygame
import os

class GameOver:
    def __init__(self, screen, clock, score):
        self.screen = screen
        self.clock = clock
        self.font = pygame.font.Font(None, 60)
        self.score = score

        # Stop background music
        pygame.mixer.music.stop()

        # Load game over sound
        sounds_path = os.path.join(os.path.dirname(__file__), "..", "assets", "sounds")
        self.gameover_sound = pygame.mixer.Sound(os.path.join(sounds_path, "gameover.wav"))
        self.gameover_sound.play()

    def run(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return "EXIT"
                if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                    return "MENU"

            self.screen.fill((0, 0, 0))

            # Centered text
            over_text = self.font.render("GAME OVER", True, (255, 0, 0))
            score_text = self.font.render(f"Score: {self.score}", True, (255, 255, 255))
            retry_text = pygame.font.Font(None, 40).render("Press ENTER for Menu", True, (255, 255, 0))

            self.screen.blit(over_text, over_text.get_rect(center=(400, 200)))
            self.screen.blit(score_text, score_text.get_rect(center=(400, 300)))
            self.screen.blit(retry_text, retry_text.get_rect(center=(400, 400)))

            pygame.display.flip()
            self.clock.tick(60)
