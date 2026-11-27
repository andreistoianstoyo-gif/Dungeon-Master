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

level_walls = []
level_floors = []

for row_index,row in enumerate(LEVEL_MAP):
    y = row_index * TILE_SIZE
    for col_index,col in enumerate(row):
        x = col_index * TILE_SIZE 
        if col == "W":
            wall = pygame.Rect(x,y,TILE_SIZE,TILE_SIZE)
            level_walls.append(wall)
        if col == ".":
            floor = pygame.Rect(x,y,TILE_SIZE,TILE_SIZE)
            level_floors.append(floor)

