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
player_width = 40
player_height = 20

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False


        pygame.draw.rect(screen, "red", (player_x,player_x, player_width,player_height))

        screen.fill("black")

        pygame.display.flip
        dt = clock.tick (60)/1000

    pygame.quit()