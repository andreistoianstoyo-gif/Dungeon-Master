import pygame
import random

TILE_SIZE = 48

LEVEL_MAP = [
    "WWWWWWWWWWWWWWWWWWWWWWWW",
    "W......................W",
    "W......................W",
    "W......................W",
    "W...P..................W",
    "W......................W",
    "W......................W",
    "W......................W",
    "WWWWWWWWWWWWWWWWWWWWWWWW",

]
wall_images = [
    pygame.transform.scale(pygame.image.load("assets/background/wall_mid.png").convert_alpha(),(TILE_SIZE,TILE_SIZE)),
]

floor_images = [
    pygame.transform.scale(pygame.image.load("assets/background/floor_1.png").convert_alpha(),(TILE_SIZE,TILE_SIZE)),
    pygame.transform.scale(pygame.image.load("assets/background/floor_2.png").convert_alpha(),(TILE_SIZE,TILE_SIZE)),
    pygame.transform.scale(pygame.image.load("assets/background/floor_3.png").convert_alpha(),(TILE_SIZE,TILE_SIZE)),
    pygame.transform.scale(pygame.image.load("assets/background/floor_4.png").convert_alpha(),(TILE_SIZE,TILE_SIZE)),
    pygame.transform.scale(pygame.image.load("assets/background/floor_5.png").convert_alpha(),(TILE_SIZE,TILE_SIZE)),
    pygame.transform.scale(pygame.image.load("assets/background/floor_6.png").convert_alpha(),(TILE_SIZE,TILE_SIZE)),
    pygame.transform.scale(pygame.image.load("assets/background/floor_7.png").convert_alpha(),(TILE_SIZE,TILE_SIZE)),
    pygame.transform.scale(pygame.image.load("assets/background/floor_8.png").convert_alpha(),(TILE_SIZE,TILE_SIZE)),
]

level_walls = []
level_floors = []
x,y = pygame.Surface.get_size(pygame.image.load("assets/sprites/knight/knight_f_idle_anim_f0.png"))
idle_animation_knight = [
    pygame.transform.scale(pygame.image.load("assets/sprites/knight/knight_f_idle_anim_f0.png").convert_alpha(),(x*3,y*3)),
    pygame.transform.scale(pygame.image.load("assets/sprites/knight/knight_f_idle_anim_f1.png").convert_alpha(),(x*3,y*3)),
    pygame.transform.scale(pygame.image.load("assets/sprites/knight/knight_f_idle_anim_f2.png").convert_alpha(),(x*3,y*3)),
    pygame.transform.scale(pygame.image.load("assets/sprites/knight/knight_f_idle_anim_f3.png").convert_alpha(),(x*3,y*3)),
]




for row_index,row in enumerate(LEVEL_MAP):
    y = row_index * TILE_SIZE
    for col_index,col in enumerate(row):
        x = col_index * TILE_SIZE 
        if col == "W":
            wall_image = random.choices(wall_images,weights=[100])[0]
            wall = pygame.Rect(x,y,TILE_SIZE,TILE_SIZE)
            level_walls.append((wall,wall_image))
        if col == "." or col == "P":
            floor_image = random.choices(floor_images,weights=[70,5,5,5,5,4,3,3])[0]
            floor = pygame.Rect(x,y,TILE_SIZE,TILE_SIZE)
            level_floors.append((floor,floor_image))
        if col == "P":
            player_start = (x,y)