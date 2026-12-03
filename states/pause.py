import pygame
import pygame_gui
from PIL import Image,ImageFilter
from states.base_state import BaseState
from settings import WIDTH,HEIGHT

class PauseState(BaseState):
    def __init__(self,game,previous_state):
        super().__init__(game)
        self.previous_state = previous_state
        self.blurred_background = self._create_blurred_background()

        self.ui_manager = pygame_gui.UIManager((WIDTH,HEIGHT))

        panel = pygame_gui.elements.UIPanel(
            relative_rect=pygame.Rect((0,0), (260,245)),
            manager = self.ui_manager,
            anchors={"center":"center"},
        )

        pygame_gui.elements.UILabel(
            relative_rect=pygame.Rect((0,16),(200,42)),
            text = "Game Resumed",
            manager=self.ui_manager,
            container=panel,
            anchors={"centerx":"centerx"},
        )

        self.resume_button = pygame_gui.elements.UIButton(
            relative_rect=pygame.Rect((0,62),(200,42)),
            text = "Resume",
            manager=self.ui_manager,
            container=panel,
            anchors = {"centerx":"centerx"},
        )

        self.restart_button = pygame_gui.elements.UIButton(
            relative_rect=pygame.Rect((0,116),(200,42)),
            text = "Restart Room",
            manager=self.ui_manager,
            container=panel,
            anchors={"centerx":"centerx"},
        )

        self.lobby_button = pygame_gui.elements.UIButton(
            relative_rect=pygame.Rect((0,170),(200,42)),
            text="Return to Lobby",
            manager=self.ui_manager,
            container=panel,
            anchors={"centerx":"centerx"},
        )

    def _create_blurred_background(self):
        screen = pygame.display.get_surface()
        snapshot = screen.copy()

        raw_bytes = pygame.image.tobytes(snapshot,"RGB")
        pil_image = Image.frombytes("RGB", snapshot.get_size(),raw_bytes)
        pil_blurred = pil_image.filter(ImageFilter.GaussianBlur(radius=6))

        background_surface = pygame.image.frombytes(pil_blurred.tobytes(),pil_blurred.size, "RGB")

        dark_tint = pygame.Surface(snapshot.get_size(),pygame.SRCALPHA)
        dark_tint.fill((10,10,18,120))
        background_surface.blit(dark_tint, (0,0))
        return background_surface

    def handle_events(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                self.game.state = self.previous_state
                return

            if event.type == pygame_gui.UI_BUTTON_PRESSED:
                if event.ui_element == self.resume_button:
                    self.game.state = self.previous_state
                elif event.ui_element == self.restart_button:
                    from states.dungeon import DungeonState
                    self.game.state = DungeonState(self.game, self.previous_state.level_num)
                elif event.ui_element == self.lobby_button:
                    from states.lobby import LobbyState
                    self.game.state = LobbyState(self.game)

            self.ui_manager.process_events(event)

    def update(self,dt):
        self.ui_manager.update(dt)

    def draw(self,screen):
        screen.blit(self.blurred_background, (0,0))
        self.ui_manager.draw_ui(screen)