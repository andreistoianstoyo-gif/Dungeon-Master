import pygame

pygame.init()
HEIGHT = 720
WIDTH = 1280
screen = pygame.display.set_mode((WIDTH,HEIGHT))
from level1 import level_walls,level_floors,player_start,wall_hitboxes
from player import idle_animation_knight,run_animation_knight
player_x,player_y = player_start
clock = pygame.time.Clock()
running = True
dt = 0
animation_timer = 0
image_index = 0
facing_left = False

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

    #map generation (drawing)
    for floor_rect,floor_image in level_floors:
        screen.blit(floor_image,floor_rect)
    for wall_rect, wall_image in level_walls:
        screen.blit(wall_image,wall_rect)
        
    


    #X-axis stuff
    if keys[pygame.K_d]:
        player_x += 300 * dt
        facing_left = False
    if keys[pygame.K_a]:
        facing_left = True
        player_x -= 300 * dt

    player.x = int(player_x)

    #map generation (hitboxes)
    for hitbox in wall_hitboxes:
        if player.colliderect(hitbox):
            player_x = old_x
            player.x = int(player_x)
    

    #Y-axis stuffs
    if keys[pygame.K_w]:
        player_y -= 300 * dt
    if keys[pygame.K_s]:
        player_y += 300 * dt

    player.y = int(player_y)

    #map generation (hitboxes)
    for hitbox in wall_hitboxes:
        if player.colliderect(hitbox):
            player_y = old_y
            player.y = int(player_y)

    
    animation_timer += dt
    if animation_timer >= 0.15:
        animation_timer = 0
        image_index = (image_index + 1) % len(idle_animation_knight)

    if player_x != old_x or player_y != old_y:
        current_list = run_animation_knight
    elif player_x == old_x or player_y == old_y:
        current_list = idle_animation_knight

    current_image = current_list[image_index]

    if facing_left:
        current_image = pygame.transform.flip(current_image,True,False)

    image_rect = current_image.get_rect(midbottom = player.midbottom)
    screen.blit(current_image,image_rect)


    
    pygame.display.flip()
    dt = clock.tick (60)/1000
pygame.quit()