import pygame

class Weapon:
    def __init__(self,image,damage,knockback,cooldown,reach):
        self.image = image
        self.damage = damage
        self.knockback = knockback
        self.cooldown = cooldown
        self.reach = reach

        self.atack_timer = 0
        self.cooldown_timer = 0

    def attack(self):
        if self.cooldown_timer <= 0:
            self.cooldown_timer = 0.16
            self.cooldown_timer = self.cooldown
            return True
        return False

    def update(self,dt):
        self.atack_timer = max(0, self.atack_timer - dt)
        self.cooldown_timer = max(0, self.cooldown_timer - dt)

    def get_hitbox(self,player_rect,facing_left):
        width, height = self.reach
        if facing_left:
            return pygame.Rect(player_rect.left - (width-4),player_rect.top - 10,width,height)
        return pygame.Rect(player_rect.left - 4,player_rect.top - 10,width,height)

    def draw(self,screen,player_rect,facing_left,camera_x,camera_y):
        image = pygame.transform.flip(self.image, True,False) if facing_left == True else self.image

        if self.attack_timer > 0:
            angle = -65 if self.atack_timer > 0.08 else -105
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
        sword_rect = rotated_sword.get_rect(
            center=(player_rect.centerx + offset_x, player_rect.centery + offset_y)
        )
        screen.blit(rotated_sword, sword_rect.move(-camera_x, -camera_y))