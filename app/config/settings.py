import pygame

class Settings:
    def __init__(self):
        info = pygame.display.Info()
        self.screen_width = int(info.current_w * 0.8)
        self.screen_height = int(info.current_h * 0.8)
        self.bg_color = (230, 230, 230)
        self.ship_speed = 3

        self.bullet_speed = 4
        self.bullet_width = 3
        self.bullet_height = 15
        self.bullet_color = (60, 60, 60)
        self.bullets_allowed = 4

        self.alien_speed = 1.0
        self.fleet_drop_speed = 10
        self.fleet_direction = 1

        self.fps = 90
