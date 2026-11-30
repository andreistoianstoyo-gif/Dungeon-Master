import pygame

class Weapon:
    def __init__(self,image,damage,knockback,cooldown,reach):
        self.image = image
        self.damage = damage
        self.knockback = knockback
        self.cooldown = cooldown
        self.reach = reach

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