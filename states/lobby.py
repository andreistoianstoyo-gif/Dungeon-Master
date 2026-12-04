import pygame
from states.base_state import BaseState
from states.dungeon import DungeonState
from settings import WIDTH, HEIGHT

class LobbyState(BaseState):

    def __init__(self,game):
        super().__init__(game)

    def handle_events(self,events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    self.game.state = DungeonState(self.game)
                elif event.key == pygame.K_ESCAPE:
                    self.game.running = False

    def draw(self,screen):
        screen.fill((30,50,80))
        text_surface = self.game.assets.fonts["big"].render("LOBBY - press ENTER", True, "white")
        subtext_surface = self.game.assets.fonts["small"].render("Press ESC to quit",True,"white")
        text_rect = text_surface.get_rect(center = (WIDTH // 2, HEIGHT // 2))
        subtext_rect = subtext_surface.get_rect(center= (WIDTH // 2, HEIGHT // 2 + 100))
        screen.blit(text_surface,text_rect)
        screen.blit(subtext_surface,subtext_rect)
        