import pygame
import random
TILE_SIZE = 48

LEVEL_MAP = [
    "ATTTTD",
    "1WWWW2",
    "L....R",
    "L.P..R",
    "L....R",
    "3TTTT4",
    "WWWWWW",
]
WALL_TILES = {
    "W":  pygame.transform.scale(pygame.image.load("assets/background/walls/wall_mid.png").convert_alpha(),(TILE_SIZE,TILE_SIZE)),
    "A":  pygame.transform.scale(pygame.image.load("assets/background/walls/wall_top_left.png").convert_alpha(),(TILE_SIZE,TILE_SIZE)),
    "D":  pygame.transform.scale(pygame.image.load("assets/background/walls/wall_top_right.png").convert_alpha(),(TILE_SIZE,TILE_SIZE)),
    "T":  pygame.transform.scale(pygame.image.load("assets/background/walls/wall_top_mid.png").convert_alpha(),(TILE_SIZE,TILE_SIZE)),
    "L":  pygame.transform.scale(pygame.image.load("assets/background/walls/wall_edge_mid_left.png").convert_alpha(),(TILE_SIZE,TILE_SIZE)),
    "R":  pygame.transform.scale(pygame.image.load("assets/background/walls/wall_edge_mid_right.png").convert_alpha(),(TILE_SIZE,TILE_SIZE)),
    "1":  pygame.transform.scale(pygame.image.load("assets/background/walls/wall_edge_left.png").convert_alpha(),(TILE_SIZE,TILE_SIZE)),
    "2":  pygame.transform.scale(pygame.image.load("assets/background/walls/wall_edge_right.png").convert_alpha(),(TILE_SIZE,TILE_SIZE)),
    "3":  pygame.transform.scale(pygame.image.load("assets/background/walls/wall_edge_bottom_left.png").convert_alpha(),(TILE_SIZE,TILE_SIZE)),
    "4":  pygame.transform.scale(pygame.image.load("assets/background/walls/wall_edge_bottom_right.png").convert_alpha(),(TILE_SIZE,TILE_SIZE)),
}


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


for row_index,row in enumerate(LEVEL_MAP):
    y = row_index * TILE_SIZE
    for col_index,col in enumerate(row):
        x = col_index * TILE_SIZE 
        if col in WALL_TILES:
            wall_image = WALL_TILES[col]
            wall = pygame.Rect(x,y,TILE_SIZE,TILE_SIZE)
            level_walls.append((wall, wall_image))
        if row_index == 0:
            if col == " ":
                floor_image = random.choices(floor_images,weights=[70,5,5,5,5,4,3,3])[0]
                floor = pygame.Rect(x,y,TILE_SIZE,TILE_SIZE)
                level_floors.append((floor,floor_image))
        else:
            floor_image = random.choices(floor_images,weights=[70,5,5,5,5,4,3,3])[0]
            floor = pygame.Rect(x,y,TILE_SIZE,TILE_SIZE)
            level_floors.append((floor,floor_image))
        if col == "P":
            player_start = (x,y)