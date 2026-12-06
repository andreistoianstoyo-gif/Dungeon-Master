import pygame


class Door:
    def __init__(self, x, y, closed_image, open_image):
        self.closed_image = closed_image
        self.open_image = open_image
        self.image = self.closed_image
        self.rect = self.image.get_rect(topleft=(x, y))
        self.is_open = False

    def open(self):
        if not self.is_open:
            self.is_open = True
            self.image = self.open_image

    def draw(self, screen, camera_x, camera_y):
        screen.blit(self.image, self.rect.move(-camera_x, -camera_y))