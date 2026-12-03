import pygame
import random

RARITIES = {
    "Common": {"colour":(210,210,210), "damage_multiplier": 1.0, "cooldown_multiplier": 1.0, "weight": 50},
    "Rare": {"colour":(80, 170, 255), "damage_multiplier": 1.25, "cooldown_multiplier": 0.92, "weight": 30},
    "Epic": {"colour":(190, 90, 255), "damage_multiplier": 1.5, "cooldown_multiplier": 0.85, "weight": 15},
    "Legendary": {"colour":(255, 195, 40), "damage_multiplier": 1.85, "cooldown_multiplier": 0.75, "weight": 5},
}

WEAPONS_DATA = {
    "sword": {
        "name": "Knight Sword",
        "image_key": "sword",
        "damage": 100,
        "knockback": 30,
        "cooldown": 0.50,
        "reach": 100,
    },
    "katana": {
        "name": "Katana",
        "image_key": "katana",
        "damage": 85,
        "knockback": 22,
        "cooldown": 0.28,
        "reach": 130,
    },
}

def create_random_weapon(assets):
    weapon_key = random.choice(list(WEAPONS_DATA.keys()))
    base = WEAPONS_DATA[weapon_key]

    rarity_names = list(RARITIES.keys())
    weights = [RARITIES[i]["weight"] for i in rarity_names]
    rarity = random.choices(rarity_names,weights=weights, k = 1)[0]
    rarity_data = RARITIES[rarity]

    damage = int(base["damage"] * rarity_data["damage_multiplier"])
    cooldown = round(base["cooldown"] * rarity_data["cooldown_multiplier"],2)

    return Weapon(
        image = assets.images[base["image_key"]],
        damage=damage,
        knockback=base["knockback"],
        cooldown=cooldown,
        reach = base["reach"],
        name = base["name"],
        rarity = rarity,
        colour = rarity_data["colour"],
    )

class Weapon:
    def __init__(self,image,damage,knockback,cooldown,reach,name = "Knight Sword", rarity = "Common", colour = (210,210,210)):
        self.image = image
        self.damage = damage
        self.knockback = knockback
        self.cooldown = cooldown
        self.reach = reach
        self.name = name
        self.rarity = rarity
        self.colour = colour

        self.attack_timer = 0
        self.cooldown_timer = 0
        self.attack_duration = 0.5
        self.hit_window = self.attack_duration / 2
        self.has_hit = False

    def attack(self):
        if self.cooldown_timer <= 0:
            self.attack_timer = self.attack_duration
            self.cooldown_timer = self.cooldown
            self.has_hit = False
            return True
        return False

    def should_do_damge(self):
        if 0 < self.attack_timer <= self.hit_window and not self.has_hit:
            self.has_hit = True
            return True
        return False

    def update(self,dt):
        self.attack_timer = max(0, self.attack_timer - dt)
        self.cooldown_timer = max(0, self.cooldown_timer - dt)

    def get_hitbox(self,player_rect,facing_left):
        width = self.reach
        height = 52
        if facing_left:
            return pygame.Rect(player_rect.left - (width-4),player_rect.top - 10,width,height)
        return pygame.Rect(player_rect.right - 4,player_rect.top - 10,width,height)

    def draw(self,screen,player_rect,facing_left,camera_x,camera_y):
        image = pygame.transform.flip(self.image, True,False) if facing_left == True else self.image

        if self.attack_timer > 0:
            angle = -65 if self.attack_timer > 0.25 else -105
            offset_x = 32
            offset_y = 2
        else:
            angle = -22
            offset_x = 14
            offset_y = -4

        if facing_left:
            angle = -angle
            offset_x = -offset_x

        rotated_sword = pygame.transform.rotate(image, angle)
        sword_rect = rotated_sword.get_rect(center=(player_rect.centerx + offset_x, player_rect.centery + offset_y))
        screen.blit(rotated_sword, sword_rect.move(-camera_x, -camera_y))
        if self.cooldown > 0:
            bar_w = 30
            bar_h = 6
            bar_x = player_rect.centerx - bar_w // 2 - camera_x
            bar_y = player_rect.top - 55 - camera_y

            progress = 1 - (self.cooldown_timer / self.cooldown)
            pygame.draw.rect(screen,(30,30,30),(bar_x,bar_y,bar_w,bar_h))
            pygame.draw.rect(screen,"white",(bar_x,bar_y,int(bar_w * progress),bar_h))