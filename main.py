import pygame

pygame.init()
HEIGHT = 540
WIDTH = 960
screen = pygame.display.set_mode((WIDTH,HEIGHT),pygame.FULLSCREEN | pygame.SCALED)
from level1 import level_walls,level_floors,player_start,wall_hitboxes,MAP_WIDTH,MAP_HEIGHT,monster_start
from player import idle_animation_knight,run_animation_knight,PLAYER_MAX_HP,draw_player_hearts,draw_sword,get_sword_hitbox
from monster import idle_animation_monster, run_animation_monster,draw_monster_hp,MONSTER_MAX_HP
from pathfinding import pathfind

font_big = pygame.font.Font(None,64)
font_small = pygame.font.Font(None,30)

player_x,player_y = player_start
monster_x, monster_y = monster_start
clock = pygame.time.Clock()
running = True
dt = 0
camera_x = 0
camera_y = 0
animation_timer = 0
image_index = 0
facing_left = False
monster_facing_left = False
monster_hp = MONSTER_MAX_HP
shift_lock = False

player_hp = PLAYER_MAX_HP
invulnerability_timer = 1
attack_timer = 0
attack_cooldown = 0

player = pygame.Rect(player_x,player_y,32,32)
monster = pygame.Rect(monster_x,monster_y,32,32)

while running:
    game_over = player_hp <= 0 or monster_hp <= 0
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if not game_over and attack_cooldown <= 0:
                attack_timer = 0.16
                attack_cooldown = 0.35
                sword_rect = get_sword_hitbox(player,facing_left)
                if monster_hp > 0 and sword_rect.colliderect(monster):
                    monster_hp = max(0,monster_hp - 25)

                    push = -24 if facing_left else 24
                    test_rect = monster.move(push,0)
                    if not any(test_rect.colliderect(w) for w in wall_hitboxes):
                        monster_x += push
                        monster.x = int(monster_x)
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LSHIFT:
                shift_lock = not shift_lock

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                player_x,player_y = player_start
                monster_x,monster_y = monster_start
                player.topleft = (int(player_x), int(player_y))
                monster.topleft = (int(monster_x), int(monster_y))
                player_hp = PLAYER_MAX_HP
                monster_hp = MONSTER_MAX_HP
                invulnerability_timer = 1.0
                attack_timer = 0

    if shift_lock:
        shift_text = "SHIFT LOCK ON"
    else:
        shift_text = "SHIFT LOCK OFF"

    shift_surface = font_small.render(shift_text,True,"white")
    
    screen.fill((34,34,34))
    
    keys = pygame.key.get_pressed()
    old_x = player_x
    old_y = player_y
    old_monster_x = monster_x
    old_monster_y = monster_y
    

    #escape the program
    if keys[pygame.K_ESCAPE]:
        running = False

    invulnerability_timer = max(0, invulnerability_timer - dt)
    attack_timer = max(0,attack_timer - dt)
    attack_cooldown = max(0,attack_cooldown - dt)

    if not game_over:
        #X-axis stuff
        if keys[pygame.K_d]:
            player_x += 300 * dt
            if not shift_lock:
                facing_left = False
        if keys[pygame.K_a]:
            player_x -= 300 * dt
            if not shift_lock:
                facing_left = True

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



        monster_x,monster_y = pathfind(monster,monster_x,monster_y,player,dt)
        if monster_hp > 0 and invulnerability_timer <= 0 and player.inflate(6,6).colliderect(monster):
            player_hp = max(0,player_hp - 1)
            invulnerability_timer = 1.0

        animation_timer += dt
        if animation_timer >= 0.15:
            animation_timer = 0
            image_index = (image_index + 1) % len(idle_animation_knight)

        if player_x != old_x or player_y != old_y:
            current_list = run_animation_knight
        else:
            current_list = idle_animation_knight

        if monster_x != old_monster_x or monster_y != old_monster_y:
            current_list_1 = run_animation_monster
        else:
            current_list_1 = idle_animation_monster

        if player.centerx < monster.centerx - 5:
            monster_facing_left = True
        elif player.centerx > monster.centerx + 5:
            monster_facing_left = False


        player_current_image = current_list[image_index]
        monster_current_image = current_list_1[image_index]

        if facing_left:
            player_current_image = pygame.transform.flip(player_current_image,True,False)
        if monster_facing_left:
            monster_current_image = pygame.transform.flip(monster_current_image,True,False)

        target_x = player.centerx - WIDTH // 2
        target_y =  player.centery - HEIGHT // 2
        camera_x += (target_x - camera_x) * 8 * dt
        camera_y += (target_y - camera_y) * 8 * dt
        camera_x = pygame.math.clamp(camera_x, 0, max(0, MAP_WIDTH - WIDTH))
        camera_y = pygame.math.clamp(camera_y, 0, max(0, MAP_HEIGHT - HEIGHT))

            #map generation (drawing)
        for floor_rect,floor_image in level_floors:
            screen.blit(floor_image,floor_rect.move(-camera_x,- camera_y))
        for wall_rect, wall_image in level_walls:
            screen.blit(wall_image,wall_rect.move(-camera_x,- camera_y))

        player_image_rect = player_current_image.get_rect(midbottom = player.midbottom)
        monster_image_rect = monster_current_image.get_rect(midbottom = monster.midbottom)


        if monster_hp > 0:
            screen.blit(monster_current_image,monster_image_rect.move(-camera_x,-camera_y))
            draw_monster_hp(screen,monster_image_rect,monster_hp,MONSTER_MAX_HP,camera_x,camera_y)
        screen.blit(player_current_image,player_image_rect.move(-camera_x,-camera_y))

        if invulnerability_timer <= 0 or int(invulnerability_timer * 15) % 2 == 0:
            screen.blit(player_current_image, player_image_rect.move(-camera_x, -camera_y))

        draw_sword(screen, player, facing_left, attack_timer, camera_x, camera_y)
        draw_player_hearts(screen, player_hp, PLAYER_MAX_HP)

        screen.blit(shift_surface,(20,500,100,100))
    if game_over:
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 150))
        screen.blit(overlay, (0, 0))

        title_text = "VICTORY!" if monster_hp <= 0 else "GAME OVER"
        title_color = (90, 230, 120) if monster_hp <= 0 else (235, 70, 70)

        title_surf = font_big.render(title_text, True, title_color)
        sub_surf = font_small.render("Press R to play again  |  ESC to quit", True, (240, 240, 240))

        screen.blit(title_surf, title_surf.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 20)))
        screen.blit(sub_surf, sub_surf.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 25)))
        

    

    pygame.display.flip()
    dt = clock.tick (60)/1000
pygame.quit()