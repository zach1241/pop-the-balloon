import pygame

class Menu:
    def __init__(self, screen, clock):
        self.screen = screen
        self.clock = clock
        self.font = pygame.font.Font("assets/ui/font.ttf", 40)

        # UI
        self.button_img = pygame.image.load("assets/ui/button.png").convert_alpha()
        self.play_button = self.button_img.get_rect(center=(400, 250))
        self.exit_button = self.button_img.get_rect(center=(400, 350))

        # Sounds
        self.click_sound = pygame.mixer.Sound("assets/sounds/click.wav")

    def run(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return "EXIT"
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if self.play_button.collidepoint(event.pos):
                        self.click_sound.play()
                        return "PLAYING"
                    if self.exit_button.collidepoint(event.pos):
                        self.click_sound.play()
                        return "EXIT"

            self.screen.fill((50, 150, 200))

            # Draw Play button
            self.screen.blit(self.button_img, self.play_button.topleft)
            play_text = self.font.render("PLAY", True, (255,255,255))
            self.screen.blit(play_text, play_text.get_rect(center=self.play_button.center))

            # Draw Exit button
            self.screen.blit(self.button_img, self.exit_button.topleft)
            exit_text = self.font.render("EXIT", True, (255,255,255))
            self.screen.blit(exit_text, exit_text.get_rect(center=self.exit_button.center))

            pygame.display.flip()
            self.clock.tick(60)
