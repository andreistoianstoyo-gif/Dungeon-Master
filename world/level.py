import pygame
import pytmx
import pyscroll
from settings import HEIGHT, WIDTH, TILE_SIZE


class Level:
    def __init__(self, tmx_path, assets=None):
        self.assets = assets
        self.tmx_data = pytmx.util_pygame.load_pygame(tmx_path)

        original_tile_width = self.tmx_data.tilewidth
        self.scale = TILE_SIZE / original_tile_width

        for idx, image in enumerate(self.tmx_data.images):
            if isinstance(image, pygame.Surface):
                new_width = int(image.get_width() * self.scale)
                new_height = int(image.get_height() * self.scale)
                self.tmx_data.images[idx] = pygame.transform.scale(image, (new_width, new_height))

        self.tmx_data.tilewidth = TILE_SIZE
        self.tmx_data.tileheight = TILE_SIZE

        self.width = self.tmx_data.width * TILE_SIZE
        self.height = self.tmx_data.height * TILE_SIZE

        self.wall_hitboxes = []
        self.player_start = (TILE_SIZE * 2, TILE_SIZE * 2)
        self.monster_spawns = []
        self.chest_spawns = []
        self.door_pos = None

        self.grid_matrix = [[1 for _ in range(self.tmx_data.width)] for _ in range(self.tmx_data.height)]

        self.parse_layers()

        map_data = pyscroll.data.TiledMapData(self.tmx_data)
        self.map_layer = pyscroll.BufferedRenderer(map_data, (WIDTH, HEIGHT))
        self.map_layer.center(self.player_start)

    def parse_layers(self):
        for layer in self.tmx_data.visible_layers:
            if isinstance(layer, pytmx.TiledTileLayer):
                if layer.name.strip().lower() == "walls":
                    for x, y, gid in layer:
                        if gid != 0:
                            tile_img = self.tmx_data.get_tile_image_by_gid(gid)
                            if isinstance(tile_img, pygame.Surface):
                                bounds = tile_img.get_bounding_rect()
                                if bounds.width > 0 and bounds.height > 0:
                                    rect = pygame.Rect(
                                        x * TILE_SIZE + bounds.x,
                                        y * TILE_SIZE + bounds.y,
                                        bounds.width,
                                        bounds.height,
                                    )
                                    self.wall_hitboxes.append(rect)
                            else:
                                self.wall_hitboxes.append(
                                    pygame.Rect(x * TILE_SIZE, y * TILE_SIZE, TILE_SIZE, TILE_SIZE)
                                )
                            self.grid_matrix[y][x] = 0

            elif isinstance(layer, pytmx.TiledObjectGroup):
                for obj in layer:
                    name = (obj.name or obj.type or "").strip().lower()
                    px = int(obj.x * self.scale)
                    py = int(obj.y * self.scale)

                    if name == "player":
                        self.player_start = (px, py)
                    elif name in ("monster", "big_zombie"):
                        self.monster_spawns.append((px, py, name))
                    elif name == "chest":
                        self.chest_spawns.append((px, py))
                    elif name in ("door", "portal"):
                        self.door_pos = (px, py)

    @property
    def camera_x(self):
        return self.map_layer.view_rect.x

    @property
    def camera_y(self):
        return self.map_layer.view_rect.y

    def update_camera(self, target_center):
        self.map_layer.center(target_center)

    def draw(self, screen):
        self.map_layer.draw(screen, screen.get_rect())