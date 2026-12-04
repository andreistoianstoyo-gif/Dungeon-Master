import pygame
import pytweening

class Floating_text:
    def __init__(self,x,y,text,colour,font,duration = 1.0):
        self.x = x
        self.start_y = y
        self.end_y = y - 80
        
        self.y = y

        self.elapsed = 0.0
        self.duration = duration
        self.finished = False

        self.image = font.render(text,True,colour).convert_alpha()

    def update(self,dt):
        self.elapsed = min(self.duration, self.elapsed + dt)
        self.progress = self.elapsed / self.duration
        self.eased = pytweening.easeOutCubic(self.progress)
        self.y = self.start_y + (self.end_y - self.start_y) * self.eased

        if self.progress > 0.5:
            fade = (self.progress - 0.5) / 0.5
            self.image.set_alpha(max(0,int(255 * (1-fade))))

        if self.elapsed >= self.duration:
            self.finished = True

    def draw(self,screen,camera_x,camera_y):
        text_rect = self.image.get_rect(center = (self.x - camera_x, self.y - camera_y))
        screen.blit(self.image, text_rect)