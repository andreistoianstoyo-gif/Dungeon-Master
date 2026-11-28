import pygame

x,y = pygame.Surface.get_size(pygame.image.load("assets/sprites/knight/knight_f_idle_anim_f0.png"))
idle_animation_knight = [
    pygame.transform.scale(pygame.image.load("assets/sprites/knight/knight_f_idle_anim_f0.png").convert_alpha(),(x*3,y*3)),
    pygame.transform.scale(pygame.image.load("assets/sprites/knight/knight_f_idle_anim_f1.png").convert_alpha(),(x*3,y*3)),
    pygame.transform.scale(pygame.image.load("assets/sprites/knight/knight_f_idle_anim_f2.png").convert_alpha(),(x*3,y*3)),
    pygame.transform.scale(pygame.image.load("assets/sprites/knight/knight_f_idle_anim_f3.png").convert_alpha(),(x*3,y*3)),
]

run_animation_knight = [
    pygame.transform.scale(pygame.image.load("assets/sprites/knight/knight_f_run_anim_f0.png").convert_alpha(),(x*3,y*3)),
    pygame.transform.scale(pygame.image.load("assets/sprites/knight/knight_f_run_anim_f1.png").convert_alpha(),(x*3,y*3)),
    pygame.transform.scale(pygame.image.load("assets/sprites/knight/knight_f_run_anim_f2.png").convert_alpha(),(x*3,y*3)),
    pygame.transform.scale(pygame.image.load("assets/sprites/knight/knight_f_run_anim_f3.png").convert_alpha(),(x*3,y*3)),
]

PLAYER_MAX_HP = 6
heart_full = pygame.transform.scale(pygame.image.load("assets/sprites/knight/ui_heart_full.png").convert_alpha(),(28,28))
heart_half = pygame.transform.scale(pygame.image.load("assets/sprites/knight/ui_heart_half.png").convert_alpha(),(28,28))
heart_empty = pygame.transform.scale(pygame.image.load("assets/sprites/knight/ui_heart_empty.png").convert_alpha(),(28,28))

sword = pygame.transform.scale(pygame.image.load("assets/sprites/sword/weapon_anime_sword.png").convert_alpha(),(20,44))

def draw_player_hearts(screen, hp, max_hp):
    total_hearts = max_hp // 2
    for i in range(total_hearts):
        x = 20 + i * 32
        y = 18
        heart_hp =  hp - i * 2

        if heart_hp > 2:
            screen.blit(heart_full,(x,y))
        elif heart_hp == 1:
            screen.blit(heart_half,(x,y))
        else:
            screen.blit(heart_empty,(x,y))

def get_sword_hitbox(player,facing_left):
    if facing_left:
        return pygame.Rect(player.left - 42, player.top - 4,42,40)
    return pygame.Rect(player.right, player.top - 4, 42,40)

def draw_sword(screen,player,facing_left,attack_timer,camera_x,camera_y):
    image = pygame.transform.flip(sword,True,False) if facing_left else sword

    if attack_timer > 0:
        angle = -60 if attack_timer > 0.08 else -100
        offset_x = 24
        offset_y = 2
    else:
        angle = -22
        offset_x = 12
        offset_y = -2
    if facing_left:
        angle = -angle
        offset_x = -offset_x

    rotated_sword = pygame.transform.rotate(image,angle)
    sword_rect = rotated_sword.get_rect(center = (player.centerx + offset_x, player.centery + offset_y))
    screen.blit(rotated_sword,sword_rect.move(-camera_x,-camera_y))