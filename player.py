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

