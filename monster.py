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

