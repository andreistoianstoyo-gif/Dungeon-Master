import pygame
from level1 import level_walls,level_floors

pygame.init()
HEIGHT = 720
WIDTH = 1280
screen = pygame.display.set_mode((WIDTH,HEIGHT))
clock = pygame.time.Clock()
running = True
dt = 0

player_x = 25
player_y = 25
player_width = 20
player_height = 40

player = pygame.Rect(player_x,player_y,player_width,player_height)



while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False



    screen.fill("black")

    keys = pygame.key.get_pressed()

    for wall in level_walls:
        pygame.draw.rect(screen,"red",wall)
    for floor in level_floors:
        pygame.draw.rect(screen,"green",floor)

    pygame.display.flip()
    dt = clock.tick (60)/1000

pygame.quit()