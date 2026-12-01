import random
import pygame
from entities.weapon import Weapon

class Loot:
    def __init__(self,x,y,loot_type):
        self.rect = pygame.Rect(x,y,20,20)
        self.loot_type = loot_type

    def apply(self,player,assets):
        if self.loot_type  == "health":
            player.hp = min(player.max_hp,player.hp + 20)
        elif self.loot_type == "weapon":
            player.weapon = Weapon(assets.images["sword"], damage = 100, knockback = 50,cooldown = 1.0,reach = 100)

    def draw(self,screen,camera_x,camera_y):
        center = (self.rect.centerx - camera_x, self.rect.centery - camera_y)
        color = (220, 50, 60) if self.loot_type == "heal" else (245, 200, 50)
        pygame.draw.circle(screen, color, center, 10)
        pygame.draw.circle(screen, "black", center, 10, 2)


class Chest:
    def __init__(self,x,y):
        self.rect = pygame.Rect(x,y,32,32)
        self.is_open = False
        self.loot_type = random.choice(["health","weapon"])

    def open(self):
        self.is_open = True
        return Loot(self.rect.centerx - 10,self.rect.bottom + 10,self.loot_type)

    def draw(self,screen,camera_x,camera_y):
        draw_rect = self.rect.move(-camera_x,-camera_y)
        colour = (85,55,30) if self.is_open else (160,105,45)
        pygame.draw.rect(screen,colour,draw_rect)
        pygame.draw.rect(screen,"black",draw_rect,2)