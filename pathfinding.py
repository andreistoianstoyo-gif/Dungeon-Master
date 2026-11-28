import pygame
from level1 import TILE_SIZE,LEVEL_MAP,TOP_OFFSET,wall_hitboxes,monster_start


def pixel_to_grid(x,y):
    x = int(x) // TILE_SIZE
    y = int(y + TOP_OFFSET) // TILE_SIZE
    return y,x

def grid_to_pixel(row,col):
    x = col * TILE_SIZE // 2
    y = row * TILE_SIZE // 2 - TOP_OFFSET
    return x,y



def pathfind(monster,monster_x,monster_y,player,dt ):
    direction = pygame.math.Vector2(player.center) - pygame.math.Vector2(monster.center)
    distance = direction.length()

    old_monster_x = monster_x
    old_monster_y = monster_y

    if 35 < distance < 350:
        direction = direction.normalize()
        
        #X-axis things
        monster_x  += direction.x * 160 * dt
        monster.x = int(monster_x)
        for hitbox in wall_hitboxes:
            if monster.colliderect(hitbox):
                monster_x = old_monster_x
                monster.x = int(monster_x)

        #Y-axis shi
        monster_y  += direction.y * 160 * dt
        monster.y = int(monster_y)
        for hitbox in wall_hitboxes:
            if monster.colliderect(hitbox):
                monster_y = old_monster_y
                monster.y = int(monster_y)

    return monster_x, monster_y


    