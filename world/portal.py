import pygame
import math

class Portal:
    def __init__(self,x,y):
        self.rect = pygame.Rect(x,y,48,48)
        self.is_active = False
        self.pulse_timer = 0

    def update(self,dt):
        self.pulse_timer += dt

    def draw(self,screen,camera_x,camera_y):
        center = (self.rect.centerx - camera_x, self.rect.centery - camera_y)

        if self.is_active == False:
            pygame.draw.circle(screen,(70,70,70),center,22)
            pygame.draw.circle(screen,(40,40,45),center,14)

        else:
            pulse = int(math.sin(self.pulse_timer * 6)* 3)
            pygame.draw.circle(screen,(140,50,220),center,24 + pulse)
            pygame.draw.circle(screen,(90,220,255),center,14 + pulse)
