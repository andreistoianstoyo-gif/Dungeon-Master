import pygame
from level1 import level_walls

pygame.init()
HEIGHT = 720
WIDTH = 1280
screen = pygame.display.set_mode((WIDTH,HEIGHT))
clock = pygame.time.Clock()
running = True
dt = 0

player_x = 100
player_y = 100
player_width = 20
player_height = 40

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill("black")

    old_x = player_x
    old_y = player_y
    
    #movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_ESCAPE]:
        running = False
    elif keys[pygame.K_w]:
        player_y -= 300 * dt
    elif keys[pygame.K_s]:
        player_y += 300 * dt
    elif keys[pygame.K_d]:
        player_x += 300 * dt
    elif keys[pygame.K_a]:
        player_x -= 300 *dt

    player = pygame.draw.rect(screen, "red", (player_x,player_y, player_width,player_height))

    #SCREEN_WRAPPING baby
    if player_x + player_width >= WIDTH:
        player_x = 0
    elif player_x <= 0:
        player_x = WIDTH - player_width
    elif player_y + player_height >= HEIGHT:
        player_y = 0
    elif player_y <= 0:
        player_y = HEIGHT - player_height

    #obstacle
    wall_x = 400
    wall_y = 400
    wall_height = 100
    wall_width = 100
    for wall in level_walls:
        pygame.draw.rect(screen,"purple",wall)
        if player.colliderect(wall):
            player_x = old_x
            pygame.draw.rect(screen, "red", (player_x,player_y, player_width,player_height))
        if player.colliderect(wall):
            player_y = old_y
            pygame.draw.rect(screen, "red", (player_x,player_y, player_width,player_height))

        



    pygame.display.flip()
    dt = clock.tick (60)/1000

pygame.quit()