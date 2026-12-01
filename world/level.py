import pygame
import json
from settings import HEIGHT,WIDTH, TILE_SIZE
import random

class Level:

    def __init__(self,json_path, assets):
        self.assets =  assets
        self.wall_tiles = self.assets.images["walls"]
        self.floor_images =  self.assets.images["floors"]
        self.portal_pos = None

        self.walls = []
        self.floors = []
        self.wall_hitboxes = []
        self.player_start = (0,0)
        self.monster_spawns = []
        self.chest_spawns = []

        self.width = WIDTH
        self.height =  HEIGHT
        
        self.load_from_json(json_path)

    def load_from_json(self, json_path):
        with open(json_path, "r") as file:
            data = json.load(file)
        level_map = data["map"]

        left_box = self.wall_tiles["L"].get_bounding_rect()
        right_box = self.wall_tiles["R"].get_bounding_rect()
        tile_box = self.wall_tiles["T"].get_bounding_rect()
        wall_box = self.wall_tiles["W"].get_bounding_rect()

        top_offset =  TILE_SIZE -  tile_box.height

        self.width = len (level_map[0]) * TILE_SIZE
        self.height =  len(level_map) * TILE_SIZE - top_offset
        above_is_void = False

        for row_index,row in enumerate(level_map):
            y = row_index * TILE_SIZE - top_offset
            for col_index,col in enumerate(row):
                x = col_index * TILE_SIZE
                if col == "X":
                    continue

                above_is_void = row_index == 0 or level_map[row_index - 1][col_index] == "X" or level_map[row_index][col_index - 1] == "X" or level_map[row_index - 1][col_index - 1]== "X"
    
                if col in self.wall_tiles:
                    wall_image = self.wall_tiles[col]
                    wall_rect = pygame.Rect(x,y,TILE_SIZE,TILE_SIZE)
                    self.walls.append((wall_rect,wall_image))

                    if col == "L":
                        self.wall_hitboxes.append(left_box.move(x,y))
                    if col == "R":
                        self.wall_hitboxes.append(right_box.move(x,y))
                    if col == "T":
                        self.wall_hitboxes.append(tile_box.move(x,y))
                    if col in ("W","H","Z","Q"):
                        self.wall_hitboxes.append(wall_box.move(x,y))
                    if col == "4":
                        self.wall_hitboxes.append(right_box.move(x,y))
                        self.wall_hitboxes.append(tile_box.move(x,y))
                    if col == "3":
                        self.wall_hitboxes.append(left_box.move(x,y))
                        self.wall_hitboxes.append(tile_box.move(x,y))
                    if col == "2":
                        self.wall_hitboxes.append(right_box.move(x,y))
                        self.wall_hitboxes.append(tile_box.move(x,y))
                    if col == "1":
                        self.wall_hitboxes.append(left_box.move(x,y))
                        self.wall_hitboxes.append(tile_box.move(x,y))
                if col == "E":
                        self.portal_pos = (x,y)
                if col == "C":
                    self.chest_spawns.append((x,y))

                if above_is_void is True:
                    if col not in self.wall_tiles:
                        floor_image = random.choices(self.floor_images,weights=[70,5,5,5,5,4,3,3])[0]
                        floor = pygame.Rect(x,y,TILE_SIZE,TILE_SIZE)
                        self.floors.append((floor,floor_image))
                else:
                    floor_image = random.choices(self.floor_images,weights=[70,5,5,5,5,4,3,3])[0]
                    floor = pygame.Rect(x,y,TILE_SIZE,TILE_SIZE)
                    self.floors.append((floor,floor_image))
                if col == "P":
                    self.player_start = (x,y)
                if col == "M":
                    self.monster_spawns.append((x,y))

    def draw(self,screen,camera_x = 0, camera_y = 0):
        for floor_rect,floor_image in self.floors:
            screen.blit(floor_image, floor_rect.move(-camera_x,-camera_y))

        for wall_rect,wall_image in self.walls:
            screen.blit(wall_image, wall_rect.move(-camera_x,-camera_y))