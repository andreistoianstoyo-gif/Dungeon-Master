import pygame
import random
TILE_SIZE = 48

LEVEL_MAP = [
    "ATTTTTTTTTTTTTTTTTTTTTTTTD",
    "1WWHWWWWWHWWWWWWWHWWWWWWH2",
    "L........................R",
    "L.P......................R",
    "L........................R",
    "L........................R",
    "L........................R",
    "L........................R",
    "L.............M..........R",
    "L........................R",
    "L........................R",
    "3TTTTTTTTTTTTTTTTTTTTTTTT4",
    "QWWWWWWWWWWWWWWWWWWWWWWWWZ",
]
WALL_TILES = {
    "W":  pygame.transform.scale(pygame.image.load("assets/background/walls/wall_mid.png").convert_alpha(),(TILE_SIZE,TILE_SIZE)),
    "H":  pygame.transform.scale(pygame.image.load("assets/background/walls/wall_hole_1.png").convert_alpha(),(TILE_SIZE,TILE_SIZE)),
    "A":  pygame.transform.scale(pygame.image.load("assets/background/walls/wall_top_left.png").convert_alpha(),(TILE_SIZE,TILE_SIZE)),
    "D":  pygame.transform.scale(pygame.image.load("assets/background/walls/wall_top_right.png").convert_alpha(),(TILE_SIZE,TILE_SIZE)),
    "T":  pygame.transform.scale(pygame.image.load("assets/background/walls/wall_top_mid.png").convert_alpha(),(TILE_SIZE,TILE_SIZE)),
    "Q":  pygame.transform.scale(pygame.image.load("assets/background/walls/wall_left.png").convert_alpha(),(TILE_SIZE,TILE_SIZE)),
    "Z":  pygame.transform.scale(pygame.image.load("assets/background/walls/wall_right.png").convert_alpha(),(TILE_SIZE,TILE_SIZE)),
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

wall_hitboxes = []

left_box = WALL_TILES["L"].get_bounding_rect()
right_box = WALL_TILES["R"].get_bounding_rect()
tile_box = WALL_TILES["T"].get_bounding_rect()
wall_box = WALL_TILES["W"].get_bounding_rect()

TOP_OFFSET = TILE_SIZE - tile_box.height

MAP_WIDTH = len(LEVEL_MAP[0]) * TILE_SIZE
MAP_HEIGHT = len(LEVEL_MAP) * TILE_SIZE - TOP_OFFSET

for row_index,row in enumerate(LEVEL_MAP):
    y = row_index * TILE_SIZE - TOP_OFFSET
    for col_index,col in enumerate(row):
        x = col_index * TILE_SIZE 
        if col in WALL_TILES:
            wall_image = WALL_TILES[col]
            wall = pygame.Rect(x,y,TILE_SIZE,TILE_SIZE)
            level_walls.append((wall, wall_image))
            if col in ("L"):
                wall_hitboxes.append(left_box.move(x,y))
            if col in ("R"):
                wall_hitboxes.append(right_box.move(x,y))
            if col == ("T"):
                wall_hitboxes.append(tile_box.move(x,y))
            if col in ("W","H","Z","Q"):
                wall_hitboxes.append(wall_box.move(x,y))
            if col == "4":
                wall_hitboxes.append(right_box.move(x,y))
                wall_hitboxes.append(tile_box.move(x,y))
            if col == "3":
                wall_hitboxes.append(left_box.move(x,y))
                wall_hitboxes.append(tile_box.move(x,y))
            if col == "2":
                wall_hitboxes.append(right_box.move(x,y))
                wall_hitboxes.append(tile_box.move(x,y))
            if col == "1":
                wall_hitboxes.append(left_box.move(x,y))
                wall_hitboxes.append(tile_box.move(x,y))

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
        if col == "M":
            monster_start = (x,y)

