import pygame
from settings import TILE_SIZE

class AssetManager:
    def __init__(self):
        #putting all the images in one place
        self.images = {}
        self.fonts = {}

        #loading methods once AssetManager is created
        self.load_fonts()
        self.load_sprites()

    def load_image(self,path,size = None, scale_factor = None):
        #loads one image and scales it if it needs to
        image = pygame.image.load(path).convert_alpha()
        if size is not None:
            image = pygame.transform.scale(image,size)
        elif scale_factor is not None:
            image = pygame.transform.scale_by(image,scale_factor)
        return image

    def load_animation(self,folder_path, prefix, frame_count, scale_factor):
        #automatically loads a list of frames for an animation
        frames = []
        for i in range (frame_count):
            full_path = f"{folder_path}/{prefix}_f{i}.png"
            frames.append(self.load_image(full_path,scale_factor=scale_factor))
        return frames

    def load_fonts(self):
        self.fonts["big"] = pygame.font.Font("assets/fonts/Jacquard24-Regular.ttf",72)
        self.fonts["small"] = pygame.font.Font(None,30)

    def load_sprites(self):
        self.images["knight_idle"] = self.load_animation(("assets/sprites/knight"),("knight_f_idle_anim"),4,scale_factor=3)
        self.images["knight_run"] = self.load_animation(("assets/sprites/knight"),("knight_f_run_anim"),4,scale_factor=3)
        self.images["chest_empty"] = self.load_animation(("assets/sprites/chest"),("chest_empty_open_anim"),3,scale_factor=3)
        self.images["chest_full"] = self.load_animation(("assets/sprites/chest"),("chest_full_open_anim"),3,scale_factor=3)
        self.images["chest_mimic"] = self.load_animation(("assets/sprites/chest"),("chest_mimic_open_anim"),3,scale_factor=3)
        self.images["coin"] = self.load_animation(("assets/sprites/chest"),("coin_anim"),4,scale_factor=3)
        #hearts and swords stuff
        
        self.images["orb"] = self.load_image("assets/tileset/frames/skull.png", size = (32,32))
        self.images["arrow"] = self.load_image("assets/tileset/frames/weapon_arrow.png", size = (32,32))
        self.images["wand"] = self.load_image("assets/tileset/frames/weapon_red_magic_staff.png", size = (28,60))
        self.images["heart_full"] = self.load_image("assets/sprites/knight/ui_heart_full.png", size = (28,28))
        self.images["heart_half"] = self.load_image("assets/sprites/knight/ui_heart_half.png", size = (28,28))
        self.images["heart_empty"] = self.load_image("assets/sprites/knight/ui_heart_empty.png", size = (28,28))
        self.images["sword"] = self.load_image("assets/sprites/sword/weapon_anime_sword.png", size = (26,58))
        self.images["katana"] = self.load_image("assets/sprites/sword/weapon_katana.png", size = (26,58))
        self.images["green_flask"] = self.load_image("assets/sprites/sword/flask_green.png", size = (32,32))
        self.images["blue_flask"] = self.load_image("assets/sprites/sword/flask_blue.png", size = (32,32))
        self.images["red_flask"] = self.load_image("assets/sprites/sword/flask_red.png", size = (32,32))
        self.images["yellow_flask"] = self.load_image("assets/sprites/sword/flask_yellow.png", size = (32,32))
        self.images["bow"] = self.load_image("assets/tileset/frames/weapon_bow.png", scale_factor=3)
        self.images["bow_drawn"] = self.load_image("assets/tileset/frames/weapon_bow_2.png", scale_factor=3)

        self.images["walls"] = {
            "c": self.load_image("assets/background/walls/wall_outer_front_left.png", size=(TILE_SIZE, TILE_SIZE)),
            "v": self.load_image("assets/background/walls/wall_top_right.png", size=(TILE_SIZE, TILE_SIZE)),
            "j": self.load_image("assets/background/walls/wall_outer_top_right.png", size=(TILE_SIZE, TILE_SIZE)),
            "o": self.load_image("assets/background/walls/wall_outer_mid_right.png", size=(TILE_SIZE, TILE_SIZE)),
            "q": self.load_image("assets/background/walls/wall_outer_top_left.png", size=(TILE_SIZE, TILE_SIZE)),
            "O": self.load_image("assets/background/walls/wall_outer_mid_left.png", size=(TILE_SIZE, TILE_SIZE)),
            "W": self.load_image("assets/background/walls/wall_mid.png", size=(TILE_SIZE, TILE_SIZE)),
            "H": self.load_image("assets/background/walls/wall_hole_1.png", size=(TILE_SIZE, TILE_SIZE)),
            "A": self.load_image("assets/background/walls/wall_top_left.png", size=(TILE_SIZE, TILE_SIZE)),
            "D": self.load_image("assets/background/walls/wall_top_right.png", size=(TILE_SIZE, TILE_SIZE)),
            "T": self.load_image("assets/background/walls/wall_top_mid.png", size=(TILE_SIZE, TILE_SIZE)),
            "Q": self.load_image("assets/background/walls/wall_left.png", size=(TILE_SIZE, TILE_SIZE)),
            "Z": self.load_image("assets/background/walls/wall_right.png", size=(TILE_SIZE, TILE_SIZE)),
            "L": self.load_image("assets/background/walls/wall_edge_mid_left.png", size=(TILE_SIZE, TILE_SIZE)),
            "R": self.load_image("assets/background/walls/wall_edge_mid_right.png", size=(TILE_SIZE, TILE_SIZE)),
            "1": self.load_image("assets/background/walls/wall_edge_left.png", size=(TILE_SIZE, TILE_SIZE)),
            "2": self.load_image("assets/background/walls/wall_edge_right.png", size=(TILE_SIZE, TILE_SIZE)),
            "3": self.load_image("assets/background/walls/wall_edge_bottom_left.png", size=(TILE_SIZE, TILE_SIZE)),
            "4": self.load_image("assets/background/walls/wall_edge_bottom_right.png", size=(TILE_SIZE, TILE_SIZE)),
        }

        self.images["monster_idle"] = self.load_animation(("assets/sprites/monster"),("big_demon_idle_anim"),4,scale_factor=2)
        self.images["monster_run"] = self.load_animation(("assets/sprites/monster"),("big_demon_run_anim"),4,scale_factor=2)

        self.images["floors"] = [
            self.load_image(("assets/background/floor_1.png"), size = (TILE_SIZE,TILE_SIZE)),
            self.load_image(("assets/background/floor_2.png"), size = (TILE_SIZE,TILE_SIZE)),
            self.load_image(("assets/background/floor_3.png"), size = (TILE_SIZE,TILE_SIZE)),
            self.load_image(("assets/background/floor_4.png"), size = (TILE_SIZE,TILE_SIZE)),
            self.load_image(("assets/background/floor_5.png"), size = (TILE_SIZE,TILE_SIZE)),
            self.load_image(("assets/background/floor_6.png"), size = (TILE_SIZE,TILE_SIZE)),
            self.load_image(("assets/background/floor_7.png"), size = (TILE_SIZE,TILE_SIZE)),
            self.load_image(("assets/background/floor_8.png"), size = (TILE_SIZE,TILE_SIZE)),
        ]