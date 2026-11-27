import pygame
from level1 import level_walls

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

    #X-axis things
    old_x = player_x
    if keys[pygame.K_d]:
        player_x += 300 * dt
    if keys[pygame.K_a]:
        player_x -= 300 * dt

    if player_x + player_width >= WIDTH or player_x <= 0:
        player_x = old_x

    player.x = int(player_x)

    for wall in level_walls:
        pygame.draw.rect(screen,"purple",wall)
        if player.colliderect(wall):
            player_x = old_x
            player.x = int(player_x)

    #Y-axis things
    old_y = player_y
    if keys[pygame.K_w]:
        player_y -= 300 * dt
    if keys[pygame.K_s]:
        player_y += 300*dt

    if player_y + player_height >= HEIGHT or player_y <= 0:
        player_y = old_y

    player.y = int(player_y)

    for wall in level_walls:
        if player.colliderect(wall):
            player_y = old_y
            player.y = int(player_y)

    pygame.draw.rect(screen,"red",player)



    pygame.display.flip()
    dt = clock.tick (60)/1000

pygame.quit()