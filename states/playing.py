import pygame
import os
from balloon_manager import BalloonManager
from score_manager import ScoreManager
from message_manager import MessageManager
from particle_manager import ParticleManager

class Playing:
    def __init__(self, screen, clock):
        self.screen = screen
        self.clock = clock

        # Background
        self.background = pygame.image.load(
            os.path.join("assets", "backgrounds", "sky.jpg")
        ).convert()
        self.background = pygame.transform.scale(self.background, (800, 600))

        # Target color map (including purple)
        self.color_map = {
            "red": (255,0,0),
            "blue": (0,0,255),
            "green": (0,255,0),
            "yellow": (255,255,0),
            "purple": (128,0,128)
        }
        self.font = pygame.font.Font(None, 30)

        # Managers
        self.balloons = BalloonManager()  # make sure base_speed & balloons_per_spawn exist
        self.score = ScoreManager()
        self.messages = MessageManager()
        self.particles = ParticleManager()

        # Sounds
        sounds_path = os.path.join("assets", "sounds")
        self.pop_sound = pygame.mixer.Sound(os.path.join(sounds_path, "pop.mp3"))
        self.message_sound = pygame.mixer.Sound(os.path.join(sounds_path, "message.wav"))

        # Music
        pygame.mixer.music.load(os.path.join(sounds_path, "bg_music.mp3"))
        pygame.mixer.music.play(-1)
        pygame.mixer.music.set_volume(0.3)

    def run(self):
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return "EXIT", self.score.current
                if event.type == pygame.MOUSEBUTTONDOWN:
                    clicked_balloon = self.balloons.check_click(event.pos)
                    if clicked_balloon:
                        if clicked_balloon.color == self.balloons.target_color:
                            # Correct balloon
                            self.pop_sound.play()
                            self.score.add(10)
                            self.particles.create_pop(clicked_balloon.rect.center)
                            self.balloons.pop_balloon(clicked_balloon)

                            # Milestone: motivational message every 100 points
                            if self.score.current % 100 == 0:
                                self.messages.trigger_message()
                                self.message_sound.play()
                                self.balloons.base_speed += 0.5
                                self.balloons.balloons_per_spawn += 1
                        else:
                            # Gentle then fade gameover
                            return self.gentle_then_fade_gameover(clicked_balloon)

            # Update managers
            self.balloons.update(self.score.current)
            self.particles.update()
            self.messages.update()

            # Draw everything
            self.screen.blit(self.background, (0,0))
            self.balloons.draw(self.screen)
            self.particles.draw(self.screen)
            self.score.draw(self.screen)
            self.messages.draw(self.screen)

            # Draw target color
            target_color_rgb = self.color_map.get(self.balloons.target_color, (255,255,0))
            target_text = self.font.render(f"Pop: {self.balloons.target_color}", True, target_color_rgb)
            self.screen.blit(target_text, (10,50))

            pygame.display.flip()
            self.clock.tick(60)

        return "GAMEOVER", self.score.current

    # --- Gentle Gameover Highlight ---
    def gentle_gameover(self, wrong_balloon):
        self.pop_sound.play()
        highlight_timer = 60
        while highlight_timer > 0:
            highlight_timer -= 1
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return "EXIT", self.score.current

            # Draw background
            self.screen.blit(self.background, (0, 0))

            # Draw balloons
            for b in self.balloons.balloons:
                if b == wrong_balloon:
                    overlay = pygame.Surface(b.rect.size, pygame.SRCALPHA)
                    overlay.fill((255,0,0,150))
                    self.screen.blit(b.image, b.rect)
                    self.screen.blit(overlay, b.rect)
                else:
                    b.draw(self.screen)

            # Draw score & target
            self.score.draw(self.screen)
            target_color_rgb = self.color_map.get(self.balloons.target_color, (255,255,0))
            target_text = self.font.render(f"Pop: {self.balloons.target_color}", True, target_color_rgb)
            self.screen.blit(target_text, (10,50))

            pygame.display.flip()
            self.clock.tick(60)

    # --- Fade-in Gameover ---
    def fade_to_gameover(self):
        overlay = pygame.Surface((800,600))
        overlay.fill((0,0,0))
        overlay_alpha = 0
        gameover_sound_played = False
        gameover_sound = pygame.mixer.Sound(os.path.join("assets","sounds","gameover.wav"))

        while overlay_alpha < 255:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return "EXIT", self.score.current

            self.screen.blit(self.background,(0,0))
            self.balloons.draw(self.screen)
            self.particles.draw(self.screen)
            self.score.draw(self.screen)

            target_color_rgb = self.color_map.get(self.balloons.target_color,(255,255,0))
            target_text = self.font.render(f"Pop: {self.balloons.target_color}", True, target_color_rgb)
            self.screen.blit(target_text,(10,50))

            overlay.set_alpha(overlay_alpha)
            self.screen.blit(overlay,(0,0))
            overlay_alpha += 5

            if not gameover_sound_played:
                pygame.mixer.music.stop()
                gameover_sound.play()
                gameover_sound_played = True

            font_big = pygame.font.Font(None,80)
            text_surf = font_big.render("GAME OVER", True, (255,255,255))
            text_rect = text_surf.get_rect(center=(400,300))
            self.screen.blit(text_surf,text_rect)

            pygame.display.flip()
            self.clock.tick(60)

        return "GAMEOVER", self.score.current

    # --- Combined Gentle + Fade ---
    def gentle_then_fade_gameover(self, wrong_balloon):
        self.gentle_gameover(wrong_balloon)
        return self.fade_to_gameover()
