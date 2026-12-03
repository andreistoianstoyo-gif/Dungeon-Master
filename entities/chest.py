import random
import pygame
from entities.weapon import create_random_weapon


class Loot:
    def __init__(self, x, y, loot_type, assets,weapon = None):
        offset_x = random.randint(-24, 24)
        offset_y = random.randint(8, 28)
        self.rect = pygame.Rect(x + offset_x, y + offset_y, 32, 32)
        self.loot_type = loot_type
        self.weapon = weapon

        if self.weapon is not None:
            self.frames = [self.weapon.image]
        else:
            loaded = assets.images[loot_type]
            self.frames = loaded if isinstance(loaded,list) else [loaded]

        self.frames_index = 0
        self.animation_timer = 0

    def update(self, dt):
        if len(self.frames) > 1:
            self.animation_timer += dt
            if self.animation_timer >= 0.12:
                self.animation_timer = 0
                self.frames_index = (self.frames_index + 1) % len(self.frames)

    def apply(self, player, assets):
        if self.weapon is not None:
            player.weapon = self.weapon
        elif self.loot_type == "red_flask":
            player.hp = min(player.max_hp, player.hp + 2)
        elif self.loot_type == "green_flask":
            player.max_hp += 2
            player.hp += 2
        elif self.loot_type == "yellow_flask":
            player.effect_timer = 8.0
        elif self.loot_type == "blue_flask":
            player.weapon.cooldown = max(0.15, player.weapon.cooldown - 0.08)
        elif self.loot_type == "coin":
            player.coins += 1

    def draw(self, screen, camera_x, camera_y):
            if self.weapon is not None:
                center = (self.rect.centerx - camera_x, self.rect.centery - camera_y)
                pygame.draw.circle(screen,self.weapon.colour,center,18,2)
    
            current_image = self.frames[self.frames_index]
            image_rect = current_image.get_rect(center = self.rect.center)
            screen.blit(current_image,image_rect.move(-camera_x,-camera_y))

class Chest:
    def __init__(self, x, y, assets):
        self.rect = pygame.Rect(x, y, 32, 32)
        self.is_open = False
        self.loot_type = random.choice(["red_flask", "green_flask", "yellow_flask", "blue_flask", "coin", "weapon"])
        self.assets = assets
        self.frame_index = 0
        self.animation_timer = 0
        self.frames = assets.images["chest_full"]

    def update(self, dt):
        if self.is_open and self.frame_index < len(self.frames) - 1:
            self.animation_timer += dt
            if self.animation_timer >= 0.1:
                self.animation_timer = 0
                self.frame_index += 1

    def open(self):
        self.is_open = True
        weapon = create_random_weapon(self.assets) if self.loot_type == "weapon" else None
        return Loot(self.rect.centerx - 16, self.rect.bottom + 8, self.loot_type, self.assets,weapon=weapon)

    def draw(self, screen, camera_x, camera_y):
        screen.blit(self.frames[self.frame_index], (self.rect.x - camera_x, self.rect.y - camera_y))