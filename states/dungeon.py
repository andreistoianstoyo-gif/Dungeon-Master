import pygame
from states.base_state import BaseState
from world.level import Level
from settings import WIDTH, HEIGHT
from world.camera import Camera
from entities.player import Player
from entities.weapon import Weapon
from entities.enemy import Enemy


class DungeonState(BaseState):
    def __init__(self,game):
        super().__init__(game)
        self.level = Level("data/level_1.json",self.game.assets)
        start_x, start_y = self.level.player_start
        self.player = Player(start_x,start_y, self.game.assets)
        self.camera = Camera(self.level.width, self.level.height)

        self.enemies = pygame.sprite.Group()
        for spawn_x,spawn_y in self.level.monster_spawns:
            monster = Enemy(spawn_x,spawn_y,self.game.assets,max_hp=100,speed=60,damage=1)
            self.enemies.add(monster)
        
        #anime_sword
        self.damage = 50
        self.knockback = 30
        self.cooldown = 0.5
        self.reach = 100
        self.weapon = Weapon(self.game.assets.images["sword"],self.damage,self.knockback,self.cooldown,self.reach)

    def handle_events(self,events):
        from states.lobby import LobbyState

        game_over = self.player.hp <= 0 or len(self.enemies) == 0

        for event in events:
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.game.state = LobbyState(self.game)
                elif event.key == pygame.K_r:
                    self.__init__(self.game)

            if not game_over:
                self.player.handle_events(event)

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                self.weapon.attack()
                


    def update(self,dt):
        game_over = self.player.hp <= 0 or len(self.enemies) == 0
        if game_over:
            return

        self.player.update(dt,self.level.wall_hitboxes)
        self.weapon.update(dt)
        self.camera.update(dt,self.player.rect)
        self.enemies.update(dt,self.player.rect,self.level.wall_hitboxes)

        if self.weapon.should_do_damge():
            sword_rect = self.weapon.get_hitbox(self.player.rect, self.player.facing_left)
            push = -self.weapon.knockback if self.player.facing_left else self.weapon.knockback
            for enemy in self.enemies:
                if sword_rect.colliderect(enemy.rect):
                    enemy.take_damage(self.weapon.damage,push,self.level.wall_hitboxes)

        for enemy in self.enemies:
            if self.player.rect.inflate(6,6).colliderect(enemy.rect):
                self.player.take_damage(enemy.damage)

    def draw(self,screen):
        screen.fill((34,34,34))
        self.level.draw(screen,self.camera.x,self.camera.y)

        for enemy in self.enemies:
            enemy.draw(screen,self.camera.x,self.camera.y)

        self.player.draw(screen,self.camera.x,self.camera.y)
        self.weapon.draw(screen,self.player.rect,self.player.facing_left,self.camera.x,self.camera.y)
        self.player.draw_player_hearts(screen)

        won = len(self.enemies) == 0
        title = "ROOM CLEARED" if won else "GAME OVER"
        colour = (90,230,120) if won else (235,70,70)

        title_surface = self.game.assets.fonts["big"].render(title,False,colour)
        subtitle_surface = self.game.assets.fonts["small"].render("Press R to restart | ESC to return to Lobby", True, "white")
        if self.player.hp <= 0 or len(self.enemies) == 0:
            screen.blit(title_surface, title_surface.get_rect(center = (WIDTH // 2, HEIGHT // 2 - 25)))
            screen.blit(subtitle_surface, subtitle_surface.get_rect(center = (WIDTH // 2, HEIGHT // 2 + 25)))
