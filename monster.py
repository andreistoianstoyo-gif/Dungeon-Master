import pygame

x,y = pygame.Surface.get_size(pygame.image.load("assets/sprites/monster/big_demon_idle_anim_f0.png"))
idle_animation_monster = [
    pygame.transform.scale(pygame.image.load("assets/sprites/monster/big_demon_idle_anim_f0.png").convert_alpha(),(x*2,y*2)),
    pygame.transform.scale(pygame.image.load("assets/sprites/monster/big_demon_idle_anim_f1.png").convert_alpha(),(x*2,y*2)),
    pygame.transform.scale(pygame.image.load("assets/sprites/monster/big_demon_idle_anim_f2.png").convert_alpha(),(x*2,y*2)),
    pygame.transform.scale(pygame.image.load("assets/sprites/monster/big_demon_idle_anim_f3.png").convert_alpha(),(x*2,y*2)),
]

run_animation_monster = [
    pygame.transform.scale(pygame.image.load("assets/sprites/monster/big_demon_run_anim_f0.png").convert_alpha(),(x*2,y*2)),
    pygame.transform.scale(pygame.image.load("assets/sprites/monster/big_demon_run_anim_f1.png").convert_alpha(),(x*2,y*2)),
    pygame.transform.scale(pygame.image.load("assets/sprites/monster/big_demon_run_anim_f2.png").convert_alpha(),(x*2,y*2)),
    pygame.transform.scale(pygame.image.load("assets/sprites/monster/big_demon_run_anim_f3.png").convert_alpha(),(x*2,y*2)),
]

MONSTER_MAX_HP = 100
def draw_monster_hp(screen,monster_image_rect,hp,max_hp,camera_x,camera_y):
    if hp < 0:
        return

    hp_bar_width = 50
    hp_bar_height = 10
    hp_bar_x = monster_image_rect.centerx - hp_bar_width // 2 - camera_x
    hp_bar_y = monster_image_rect.top - 10 - camera_y

    current_width = int(hp_bar_width * (hp / max_hp))

    pygame.draw.rect(screen, (60,20,20), (hp_bar_x,hp_bar_y,hp_bar_width,hp_bar_height))
    pygame.draw.rect(screen, (200,40,40), (hp_bar_x,hp_bar_y,current_width,hp_bar_height))
    pygame.draw.rect(screen, "black", (hp_bar_x,hp_bar_y,hp_bar_width,hp_bar_height),1)