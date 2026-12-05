import random
import pygame
from entities.projectiles import Projectile

RARITIES = {
    "Common": {"colour": (210, 210, 210), "damage_multiplier": 1.0, "cooldown_multiplier": 1.0, "weight": 50},
    "Rare": {"colour": (80, 170, 255), "damage_multiplier": 1.25, "cooldown_multiplier": 0.92, "weight": 30},
    "Epic": {"colour": (190, 90, 255), "damage_multiplier": 1.5, "cooldown_multiplier": 0.85, "weight": 15},
    "Legendary": {"colour": (255, 195, 40), "damage_multiplier": 1.85, "cooldown_multiplier": 0.75, "weight": 5},
    "Mythic": {"colour": (45, 195, 200), "damage_multiplier": 2.20, "cooldown_multiplier": 0.60, "weight": 1},
}

WEAPONS_DATA = {
    "sword": {
        "type": "melee",
        "name": "Knight Sword",
        "image_key": "sword",
        "damage": 100,
        "knockback": 30,
        "cooldown": 0.50,
        "reach": 110,
    },
    "katana": {
        "type": "melee",
        "name": "Katana",
        "image_key": "katana",
        "damage": 45,
        "knockback": 22,
        "cooldown": 0.28,
        "reach": 130,
    },
    "dagger": {
        "type": "melee",
        "name": "Dagger",
        "image_key": "dagger",
        "damage": 30,
        "knockback": 10,
        "cooldown": 0.15,
        "reach": 30,
    },
    "hammer": {
        "type": "melee",
        "name": "Hammer",
        "image_key": "hammer",
        "damage": 75,
        "knockback": 50,
        "cooldown": 0.7,
        "reach": 150,
    },
    "club": {
        "type": "melee",
        "name": "Club",
        "image_key": "club",
        "damage": 65,
        "knockback": 30,
        "cooldown": 0.5,
        "reach": 130,
    },
    "axe": {
        "type": "melee",
        "name": "Axe",
        "image_key": "axe",
        "damage": 110,
        "knockback": 35,
        "cooldown": 0.35,
        "reach": 115,
    },
    "mace": {
        "type": "melee",
        "name": "Mace",
        "image_key": "mace",
        "damage": 70,
        "knockback": 45,
        "cooldown": 0.45,
        "reach": 120,
    },
    "machete": {
        "type": "melee",
        "name": "Machete",
        "image_key": "machete",
        "damage": 50,
        "knockback": 30,
        "cooldown": 0.25,
        "reach": 120,
    },
    "double_axe": {
        "type": "melee",
        "name": "Double Axe",
        "image_key": "double_axe",
        "damage": 150,
        "knockback": 60,
        "cooldown": 1.0,
        "reach": 150,
    },
    "bow": {
        "type": "ranged",
        "name": "Hunter Bow",
        "image_key": "bow",
        "active_image_key": "bow_drawn",
        "proj_image_key": "arrow",
        "rotate_proj": True,
        "damage": 75,
        "knockback": 15,
        "cooldown": 0.42,
        "proj_speed": 520,
    },
    "wand": {
        "type": "ranged",
        "name": "Arcane Wand",
        "image_key": "wand",
        "proj_image_key": "orb",
        "rotate_proj": False,
        "damage": 115,
        "knockback": 12,
        "cooldown": 0.65,
        "proj_speed": 360,
    },
}


def create_random_weapon(assets,weapon_key = None ):
    if weapon_key is None:
        weapon_key = random.choice(list(WEAPONS_DATA.keys()))
    base = WEAPONS_DATA[weapon_key]

    rarity_names = list(RARITIES.keys())
    weights = [RARITIES[i]["weight"] for i in rarity_names]
    rarity = random.choices(rarity_names, weights=weights, k=1)[0]
    rarity_data = RARITIES[rarity]

    damage = int(base["damage"] * rarity_data["damage_multiplier"])
    cooldown = round(base["cooldown"] * rarity_data["cooldown_multiplier"], 2)
    image = assets.images[base["image_key"]]
    active_image = assets.images.get(base.get("active_image_key"))

    if base.get("type") == "ranged":
        return RangedWeapon(
            image=image,
            proj_image=assets.images[base["proj_image_key"]],
            damage=damage,
            knockback=base["knockback"],
            cooldown=cooldown,
            proj_speed=base["proj_speed"],
            name=base["name"],
            rarity=rarity,
            colour=rarity_data["colour"],
            rotate_proj=base.get("rotate_proj", True),
            active_image=active_image,
        )

    return Weapon(
        image=image,
        damage=damage,
        knockback=base["knockback"],
        cooldown=cooldown,
        reach=base["reach"],
        name=base["name"],
        rarity=rarity,
        colour=rarity_data["colour"],
        active_image=active_image,
    )


class Weapon:
    def __init__(self, image, damage, knockback, cooldown, reach, name="Knight Sword", rarity="Common", colour=(210, 210, 210), active_image=None):
        self.image = image
        self.active_image = active_image if active_image is not None else image
        self.damage = damage
        self.knockback = knockback
        self.cooldown = cooldown
        self.reach = reach
        self.name = name
        self.rarity = rarity
        self.colour = colour
        self.is_ranged = False

        self.attack_timer = 0
        self.cooldown_timer = 0
        self.attack_duration = min(0.5, cooldown * 0.8)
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
        if self.is_ranged:
            return False
        if 0 < self.attack_timer <= self.hit_window and not self.has_hit:
            self.has_hit = True
            return True
        return False

    def update(self, dt):
        self.attack_timer = max(0, self.attack_timer - dt)
        self.cooldown_timer = max(0, self.cooldown_timer - dt)

    def get_hitbox(self, player_rect, facing_left):
        width = self.reach
        height = 52
        if facing_left:
            return pygame.Rect(player_rect.left - (width - 4), player_rect.top - 10, width, height)
        return pygame.Rect(player_rect.right - 4, player_rect.top - 10, width, height)

    def draw(self, screen, player_rect, facing_left, camera_x, camera_y):
        base_image = self.active_image if self.attack_timer > 0 else self.image
        image = pygame.transform.flip(base_image, True, False) if facing_left else base_image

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
            pygame.draw.rect(screen, (30, 30, 30), (bar_x, bar_y, bar_w, bar_h))
            pygame.draw.rect(screen, "white", (bar_x, bar_y, int(bar_w * progress), bar_h))


class RangedWeapon(Weapon):
    def __init__(self, image, proj_image, damage, knockback, cooldown, proj_speed, name, rarity="Common", colour=(210, 210, 210), rotate_proj=True, active_image=None):
        super().__init__(image, damage, knockback, cooldown, reach=0, name=name, rarity=rarity, colour=colour, active_image=active_image)
        self.is_ranged = True
        self.proj_image = proj_image
        self.proj_speed = proj_speed
        self.rotate_proj = rotate_proj

    def spawn_projectile(self, origin_pos, target_pos):
        return Projectile(
            x=origin_pos[0],
            y=origin_pos[1],
            target_x=target_pos[0],
            target_y=target_pos[1],
            image=self.proj_image,
            speed=self.proj_speed,
            damage=self.damage,
            knockback=self.knockback,
            colour=self.colour,
            rotate=self.rotate_proj,
        )

    def draw(self, screen, player_rect, facing_left, camera_x, camera_y):
            base_image = self.active_image if self.attack_timer > 0 else self.image
            image = pygame.transform.flip(base_image, True, False) if facing_left else base_image

            if self.attack_timer > 0:
                offset_x = 10
                offset_y = 2
            else:
                offset_x = 14
                offset_y = -4
    
            if facing_left:
                offset_x = -offset_x
            
            bow_rect = image.get_rect(center=(player_rect.centerx + offset_x,player_rect.centery + offset_y))
            screen.blit(image,  bow_rect.move(-camera_x,-camera_y))
    
            if self.cooldown > 0:
                bar_w = 30
                bar_h = 6
                bar_x = player_rect.centerx - bar_w // 2 - camera_x
                bar_y = player_rect.top - 55 - camera_y
    
                progress = 1 - (self.cooldown_timer / self.cooldown)
                pygame.draw.rect(screen, (30, 30, 30), (bar_x, bar_y, bar_w, bar_h))
                pygame.draw.rect(screen, "white", (bar_x, bar_y, int(bar_w * progress), bar_h))