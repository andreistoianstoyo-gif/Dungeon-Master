import pygame
from states.base_state import BaseState
from world.level import Level
from settings import WIDTH, HEIGHT
from world.camera import Camera
from entities.player import Player
from entities.weapon import Weapon


class DungeonState(BaseState):
    def __init__(self,game):
        super().__init__(game)
        self.level = Level("data/level_1.json",self.game.assets)
        start_x, start_y = self.level.player_start
        self.player = Player(start_x,start_y, self.game.assets)
        self.camera = Camera(self.level.width, self.level.height)
        #anime_sword
        self.damage = 50
        self.knockback = 30
        self.cooldown = 0.5
        self.reach = 100
        self.weapon = Weapon(self.game.assets.images["sword"],self.damage,self.knockback,self.cooldown,self.reach)

    def handle_events(self,events):
        from states.lobby import LobbyState
        for event in events:
            self.player.handle_events(event)
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.game.state = LobbyState(self.game)
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                self.weapon.attack()

    def update(self,dt):
        self.player.update(dt,self.level.wall_hitboxes)
        self.weapon.update(dt)
        self.camera.update(dt,self.player.rect)

    def draw(self,screen):
        screen.fill((34,34,34))
        self.level.draw(screen,self.camera.x,self.camera.y)
        self.player.draw(screen,self.camera.x,self.camera.y)
        self.weapon.draw(screen,self.player.rect,self.player.facing_left,self.camera.x,self.camera.y)
        self.player.draw_player_hearts(screen)
        text_surface = self.game.assets.fonts["big"].render("DUNGEON - press ESC", True, "white")
        text_rect = text_surface.get_rect(center = (WIDTH // 2, HEIGHT // 2))
        screen.blit(text_surface,text_rect)