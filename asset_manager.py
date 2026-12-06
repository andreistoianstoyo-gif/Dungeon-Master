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
        self.images["double_axe"] = self.load_image("assets/tileset/frames/weapon_double_axe.png", size = (32,48))
        self.images["machete"] = self.load_image("assets/tileset/frames/weapon_machete.png", size = (16,64))
        self.images["mace"] = self.load_image("assets/tileset/frames/weapon_mace.png", size = (24,64))
        self.images["axe"] = self.load_image("assets/tileset/frames/weapon_axe.png", size = (32,32))
        self.images["club"] = self.load_image("assets/tileset/frames/weapon_baton_with_spikes.png", size = (32,32))
        self.images["hammer"] = self.load_image("assets/tileset/frames/weapon_big_hammer.png", size = (24,72))
        self.images["dagger"] = self.load_image("assets/tileset/frames/weapon_knife.png", size = (16,32))
        self.images["orb"] = self.load_image("assets/tileset/frames/skull.png", size = (32,32))
        self.images["arrow"] = self.load_image("assets/tileset/frames/weapon_arrow.png", size = (32,32))
        self.images["wand"] = self.load_image("assets/tileset/frames/weapon_red_magic_staff.png", size = (16,48))
        self.images["heart_full"] = self.load_image("assets/sprites/knight/ui_heart_full.png", size = (28,28))
        self.images["heart_half"] = self.load_image("assets/sprites/knight/ui_heart_half.png", size = (28,28))
        self.images["heart_empty"] = self.load_image("assets/sprites/knight/ui_heart_empty.png", size = (28,28))
        self.images["sword"] = self.load_image("assets/sprites/sword/weapon_anime_sword.png", size = (26,58))
        self.images["katana"] = self.load_image("assets/sprites/sword/weapon_katana.png", size = (16,56))
        self.images["green_flask"] = self.load_image("assets/sprites/sword/flask_green.png", size = (32,32))
        self.images["blue_flask"] = self.load_image("assets/sprites/sword/flask_blue.png", size = (32,32))
        self.images["red_flask"] = self.load_image("assets/sprites/sword/flask_red.png", size = (32,32))
        self.images["yellow_flask"] = self.load_image("assets/sprites/sword/flask_yellow.png", size = (32,32))
        self.images["bow"] = self.load_image("assets/tileset/frames/weapon_bow.png", scale_factor=3)
        self.images["bow_drawn"] = self.load_image("assets/tileset/frames/weapon_bow_2.png", scale_factor=3)
        self.images["monster_idle"] = self.load_animation(("assets/sprites/monster"),("big_demon_idle_anim"),4,scale_factor=2)
        self.images["monster_run"] = self.load_animation(("assets/sprites/monster"),("big_demon_run_anim"),4,scale_factor=2)
        self.images["big_zombie_idle"] = self.load_animation(("assets/sprites/monster"),("big_zombie_idle_anim"),4,scale_factor=2)
        self.images["big_zombie_run"] = self.load_animation(("assets/sprites/monster"),("big_zombie_run_anim"),4,scale_factor=2)
        self.images["door_closed"] = self.load_image("assets/tileset/frames/doors_leaf_closed.png", size=(TILE_SIZE * 2, TILE_SIZE * 2))
        self.images["door_open"] = self.load_image("assets/tileset/frames/doors_leaf_open.png", size=(TILE_SIZE * 2, TILE_SIZE * 2))