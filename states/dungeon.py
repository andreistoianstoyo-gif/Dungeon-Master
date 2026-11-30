import pygame
from states.base_state import BaseState
from world.level import Level
from settings import WIDTH, HEIGHT

class DungeonState(BaseState):
    def __init__(self,game):
        super().__init__(game)
        self.level = Level("data/level_1.json",self.game.assets)

    def handle_events(self,events):
        from states.lobby import LobbyState
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.game.state = LobbyState(self.game)

    def draw(self,screen):
        screen.fill((80,30,50))
        self.level.draw(screen)
        text_surface = self.game.assets.fonts["big"].render("DUNGEON - press ESC", True, "white")
        text_rect = text_surface.get_rect(center = (WIDTH // 2, HEIGHT // 2))
        screen.blit(text_surface,text_rect)