import pygame


pygame.init()
HEIGHT = 720
WIDTH = 1280
screen = pygame.display.set_mode((WIDTH,HEIGHT))
from level1 import level_walls,level_floors,player_start
player_x,player_y = player_start
clock = pygame.time.Clock()
running = True
dt = 0


while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False


    screen.fill((34,34,34))
    player = 
    keys = pygame.key.get_pressed()

    for floor_rect,floor_image in level_floors:
        screen.blit(floor_image,floor_rect)
    for wall_rect, wall_image in level_walls:
        screen.blit(wall_image,wall_rect)

    pygame.display.flip()
    dt = clock.tick (60)/1000

pygame.quit()