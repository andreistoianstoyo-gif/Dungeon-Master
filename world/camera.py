import pygame
from settings import WIDTH,HEIGHT

class Camera:
    def __init__(self,map_width,map_height):
        self.x = 0
        self.y = 0
        self.map_width = map_width
        self.map_height =  map_height

    def update(self,dt,target_rect):
        target_x =  target_rect.centerx - WIDTH // 2
        target_y = target_rect.centery - HEIGHT // 2

        self.x += (target_rect - self.x) * 8 * dt
        self.y += (target_rect - self.y) * 8 * dt

        self.x = pygame.math.clamp(self.x,0,max(0,self.map_width - WIDTH))
        self.y = pygame.math.clamp(self.y,0,max(0,self.map_height - HEIGHT))