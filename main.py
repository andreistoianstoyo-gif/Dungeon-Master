import pygame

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

    pygame.draw.rect(screen, "red", (player_x,player_y, player_width,player_height))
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


    if player_x + player_width >= WIDTH:
        player_x = 0
    elif player_x <= 0:
        player_x = WIDTH - player_width
    elif player_y + player_height >= HEIGHT:
        player_y = 0
    elif player_y <= 0:
        player_y = HEIGHT - player_height
    pygame.display.flip()
    dt = clock.tick (60)/1000

pygame.quit()