import pygame
from PIL import Image
from pathfinding.core.grid import Grid
from pathfinding.core.diagonal_movement import DiagonalMovement
from pathfinding.finder.a_star import AStarFinder
from settings import TILE_SIZE


def make_white_flash(surface: pygame.Surface) -> pygame.Surface:
    raw = pygame.image.tobytes(surface, "RGBA", False)
    pil_img = Image.frombytes("RGBA", surface.get_size(), raw)
    _, _, _, alpha = pil_img.split()
    white = Image.new("L", surface.get_size(), 255)
    flash_img = Image.merge("RGBA", (white, white, white, alpha))
    return pygame.image.frombytes(flash_img.tobytes(), flash_img.size, "RGBA").convert_alpha()


class Enemy(pygame.sprite.Sprite):
    def __init__(self, x, y, assets, max_hp, speed, damage, enemy_type="monster"):
        super().__init__()
        self.assets = assets
        if enemy_type == "big_zombie":
            self.idle_frames = self.assets.images["big_zombie_idle"]
            self.run_frames = self.assets.images["big_zombie_run"]
        else:
            self.idle_frames = self.assets.images["monster_idle"]
            self.run_frames = self.assets.images["monster_run"]

        self.idle_flash = [make_white_flash(f) for f in self.idle_frames]
        self.run_flash = [make_white_flash(f) for f in self.run_frames]

        self.image = self.idle_frames[0]
        self.rect = pygame.Rect(x, y, 32, 32)
        self.pos = pygame.math.Vector2(x, y)

        self.max_hp = max_hp
        self.speed = speed
        self.damage = damage
        self.hp = max_hp

        self.facing_left = False
        self.animation_timer = 0.0
        self.image_index = 0

        self.path = []
        self.path_timer = 0.0
        self.hit_flash_timer = 0.0

    def take_damage(self, amount, knockback_x, wall_hitboxes):
        self.hp = max(0, self.hp - amount)
        self.hit_flash_timer = 0.12

        test_rect = self.rect.move(knockback_x, 0)
        if not any(test_rect.colliderect(w) for w in wall_hitboxes):
            self.pos.x += knockback_x
            self.rect.x = int(self.pos.x)

        if self.hp <= 0:
            self.kill()

    def _get_walkable_node(self, grid, col, row):
        node = grid.node(col, row)
        if node.walkable:
            return node
        for dc in (-1, 0, 1):
            for dr in (-1, 0, 1):
                nc, nr = col + dc, row + dr
                if 0 <= nc < grid.width and 0 <= nr < grid.height:
                    neighbor = grid.node(nc, nr)
                    if neighbor.walkable:
                        return neighbor
        return node

    def _recalculate_path(self, player_rect, grid_matrix):
        rows = len(grid_matrix)
        cols = len(grid_matrix[0])

        start_col = max(0, min(cols - 1, self.rect.centerx // TILE_SIZE))
        start_row = max(0, min(rows - 1, self.rect.centery // TILE_SIZE))
        end_col = max(0, min(cols - 1, player_rect.centerx // TILE_SIZE))
        end_row = max(0, min(rows - 1, player_rect.centery // TILE_SIZE))

        if (start_col, start_row) == (end_col, end_row):
            self.path = []
            return

        grid = Grid(matrix=grid_matrix)
        start_node = self._get_walkable_node(grid, start_col, start_row)
        end_node = self._get_walkable_node(grid, end_col, end_row)

        finder = AStarFinder(diagonal_movement=DiagonalMovement.only_when_no_obstacle)
        found_path, _ = finder.find_path(start_node, end_node, grid)
        self.path = [
            (n.x if hasattr(n, "x") else n[0], n.y if hasattr(n, "y") else n[1])
            for n in found_path[1:]
        ]

    def move_toward_player(self, dt, player_rect, wall_hitboxes, grid_matrix=None):
        my_center = pygame.math.Vector2(self.rect.center)
        player_center = pygame.math.Vector2(player_rect.center)
        distance = my_center.distance_to(player_center)

        is_moving = False
        if 35 < distance < 450:
            direction = pygame.math.Vector2(0, 0)

            if grid_matrix and distance > TILE_SIZE * 1.5:
                self.path_timer -= dt
                if self.path_timer <= 0:
                    self.path_timer = 0.2
                    self._recalculate_path(player_rect, grid_matrix)

                if self.path:
                    next_col, next_row = self.path[0]
                    target = pygame.math.Vector2(
                        next_col * TILE_SIZE + TILE_SIZE // 2,
                        next_row * TILE_SIZE + TILE_SIZE // 2,
                    )
                    step = target - my_center
                    if step.length() < 8:
                        self.path.pop(0)
                    elif step.length() > 0:
                        direction = step.normalize()
                else:
                    direction = (player_center - my_center).normalize()
            else:
                direction = (player_center - my_center).normalize()

            if direction.length() > 0:
                is_moving = True

                old_x = self.pos.x
                self.pos.x += direction.x * self.speed * dt
                self.rect.x = int(self.pos.x)
                for hitbox in wall_hitboxes:
                    if self.rect.colliderect(hitbox):
                        self.pos.x = old_x
                        self.rect.x = int(self.pos.x)

                old_y = self.pos.y
                self.pos.y += direction.y * self.speed * dt
                self.rect.y = int(self.pos.y)
                for hitbox in wall_hitboxes:
                    if self.rect.colliderect(hitbox):
                        self.pos.y = old_y
                        self.rect.y = int(self.pos.y)

        if player_rect.centerx < self.rect.centerx - 5:
            self.facing_left = True
        elif player_rect.centerx > self.rect.centerx + 5:
            self.facing_left = False

        return is_moving

    def separate(self,enemies,wall_hitboxes,dt):
        my_center = pygame.math.Vector2(self.rect.center)
        for other in enemies:
            if other is self:
                continue
            other_center = pygame.math.Vector2(other.rect.center)
            diff = my_center - other_center
            distance = diff.length()

            if distance < 30:
                push_dir = diff.normalize() if distance > 0 else pygame.math.Vector2(1,0)
                push = push_dir * 90 * dt

                old_x = self.pos.x
                self.pos.x += push.x
                self.rect.x = int(self.pos.x)
                if any(self.rect.colliderect(w) for w in wall_hitboxes):
                    self.pos.x = old_x
                    self.rect.x = int(self.pos.x)

                old_y = self.pos.y
                self.pos.y += push.y
                self.rect.y = int(self.pos.y)
                if any(self.rect.colliderect(w) for w in wall_hitboxes):
                    self.pos.y = old_y
                    self.rect.y = int(self.pos.y)


    def animate(self, dt, is_moving):
        use_flash = self.hit_flash_timer > 0
        if is_moving:
            frames = self.run_flash if use_flash else self.run_frames
        else:
            frames = self.idle_flash if use_flash else self.idle_frames

        self.animation_timer += dt
        if self.animation_timer >= 0.15:
            self.animation_timer = 0.0
            self.image_index = (self.image_index + 1) % len(frames)

        current_frame = frames[self.image_index % len(frames)]
        if self.facing_left:
            current_frame = pygame.transform.flip(current_frame, True, False)

        self.image = current_frame

    def update(self, dt, player_rect, wall_hitboxes, grid_matrix=None):
        if self.hit_flash_timer > 0:
            self.hit_flash_timer = max(0.0, self.hit_flash_timer - dt)
        is_moving = self.move_toward_player(dt, player_rect, wall_hitboxes, grid_matrix)
        self.animate(dt, is_moving)

    def draw(self, screen, camera_x, camera_y):
        image_rect = self.image.get_rect(midbottom=self.rect.midbottom).move(-camera_x, -camera_y)
        screen.blit(self.image, image_rect)

        hp_bar_width = 50
        hp_bar_height = 10
        hp_bar_x = image_rect.centerx - hp_bar_width // 2
        hp_bar_y = image_rect.top - 10
        current_width = int(hp_bar_width * (self.hp / self.max_hp))

        pygame.draw.rect(screen, (60, 20, 20), (hp_bar_x, hp_bar_y, hp_bar_width, hp_bar_height))
        pygame.draw.rect(screen, (200, 40, 40), (hp_bar_x, hp_bar_y, current_width, hp_bar_height))
        pygame.draw.rect(screen, "black", (hp_bar_x, hp_bar_y, hp_bar_width, hp_bar_height), 2)