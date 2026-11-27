import pygame

pygame.init()
HEIGHT = 720
WIDTH = 1280
screen = pygame.display.set_mode((WIDTH,HEIGHT))
from level1 import level_walls,level_floors,player_start,idle_animation_knight
player_x,player_y = player_start
clock = pygame.time.Clock()
running = True
dt = 0

player = pygame.Rect(player_x,player_y,32,32)

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

 
    screen.fill((34,34,34))
    
    keys = pygame.key.get_pressed()
    old_x = player_x
    old_y = player_y


    #escape the program
    if keys[pygame.K_ESCAPE]:
        running = False

    #map generation
    for floor_rect,floor_image in level_floors:
        screen.blit(floor_image,floor_rect)
    for wall_rect, wall_image in level_walls:
        screen.blit(wall_image,wall_rect)
        

    #X-axis stuff
    if keys[pygame.K_d]:
        player_x += 300 * dt
    if keys[pygame.K_a]:
        player_x -= 300 * dt

    player.x = int(player_x)

    for wall_rect, wall_image in level_walls:
        if player.colliderect(wall_rect):
            player_x = old_x
            player.x = int(player_x)
    
      

    #Y-axis stuffs
    if keys[pygame.K_w]:
        player_y -= 300 * dt
    if keys[pygame.K_s]:
        player_y += 300 * dt

    player.y = int(player_y)

    for wall_rect, wall_image in level_walls:
        if player.colliderect(wall_rect):
            player_y = old_y
            player.y = int(player_y)

    


    pygame.draw.rect(screen,"red",player)
    for knight_image in idle_animation_knight:
        screen.blit(knight_image,(0,0))
    
    pygame.display.flip()
    dt = clock.tick (60)/1000
pygame.quit()