import pygame
from settings import WIDTH,HEIGHT
from asset_manager import AssetManager
from states.lobby import LobbyState
from states.base_state import BaseState
from states.dungeon import DungeonState



class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH,HEIGHT),pygame.FULLSCREEN | pygame.SCALED)
        self.clock = pygame.time.Clock()
        self.running = True
        self.assets = AssetManager()
        self.state = LobbyState(self)

    def run(self):
        dt = 0
        while self.running:
            events = pygame.event.get()
            for event in events:
                if event.type == pygame.QUIT:
                    self.running = False

            self.state.handle_events(events)
            self.state.update(dt)
            self.state.draw(self.screen)

            pygame.display.flip()
            dt = self.clock.tick (60)/1000

game = Game()
game.run()