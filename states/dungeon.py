import os
import random
import pygame
from states.base_state import BaseState
from world.level import Level
from settings import WIDTH, HEIGHT
from entities.player import Player
from entities.enemy import Enemy
from world.portal import Portal
from entities.chest import Chest
from ui.floating_text import Floating_text
from ui.tooltip import draw_weapon_tooltip

LOOT_POPUPS = {
            "red_flask": ("+2HP",(235,75,75)),
            "green_flask": ("+2 MAX HP",(85, 225, 110)),
            "yellow_flask": ("+Speed (8s)",(245, 220, 70)),
            "blue_flask": ("+Attack speed",(80, 185, 255)),
            "coin": ("+1 coin",(255, 215, 0)),
            "katana": ("+Katana!",(210, 140, 255)),
        }

class DungeonState(BaseState):
    def __init__(self, game, level_num=1, player=None):
        super().__init__(game)
        self.level_num = level_num
        self.level = Level(f"data/level_{level_num}.tmx", self.game.assets)

        start_x, start_y = self.level.player_start
        if player is None:
            self.player = Player(start_x, start_y, self.game.assets)
        else:
            self.player = player
            self.player.pos = pygame.math.Vector2(start_x, start_y)
            self.player.rect.topleft = (start_x, start_y)

        self.portal = Portal(*self.level.portal_pos) if self.level.portal_pos else None
        self.dungeon_complete = False

        self.enemies = pygame.sprite.Group()
        for spawn_x, spawn_y in self.level.monster_spawns:
            monster = Enemy(spawn_x, spawn_y, self.game.assets, max_hp=300, speed=60, damage=1)
            self.enemies.add(monster)

        self.chests = [Chest(cx, cy, self.game.assets) for cx, cy in self.level.chest_spawns]
        self.loots = []
        self.nearby_weapons_loot = None
        self.floating_text = []
        self.shake_timer = 0.0
        self.projectiles = []

        

    def handle_events(self, events):
        from states.lobby import LobbyState

        game_over = self.player.hp <= 0 or self.dungeon_complete
        for event in events:
            if event.type == pygame.KEYDOWN:
                
                if event.key == pygame.K_ESCAPE:
                    from states.pause import PauseState
                    self.game.state = PauseState(self.game, self)
                elif event.key == pygame.K_r:
                    self.__init__(self.game)
                elif event.key == pygame.K_e and not game_over:
                    player_center = pygame.math.Vector2(self.player.rect.center)
                    opened_chest = False
                    for chest in self.chests:
                        if not chest.is_open and player_center.distance_to(chest.rect.center) < 65:
                            self.loots.append(chest.open())
                            opened_chest = True
                            break

                    if not opened_chest and self.nearby_weapons_loot is not None:
                        old_weapon = self.player.weapon
                        new_weapon = self.nearby_weapons_loot.weapon

                        self.player.weapon = new_weapon
                        self.nearby_weapons_loot.weapon = old_weapon
                        self.nearby_weapons_loot.frames = [old_weapon.image]

                        self.floating_text.append(
                            Floating_text(
                                self.player.rect.centerx,
                                self.player.rect.top - 10,
                                f"Equipped: {new_weapon.rarity} {new_weapon.name}",
                                new_weapon.colour,
                                self.game.assets.fonts["small"],
                            )
                        )
                elif event.key == pygame.K_1:
                    from entities.weapon import create_random_weapon
                    self.player.weapon = create_random_weapon(self.game.assets, "sword")
                elif event.key == pygame.K_2:
                    from entities.weapon import create_random_weapon
                    self.player.weapon = create_random_weapon(self.game.assets, "katana")
                elif event.key == pygame.K_3:
                    from entities.weapon import create_random_weapon
                    self.player.weapon = create_random_weapon(self.game.assets, "bow")
                elif event.key == pygame.K_4:
                    from entities.weapon import create_random_weapon
                    self.player.weapon = create_random_weapon(self.game.assets, "wand")
                elif event.key == pygame.K_5:
                    from entities.weapon import create_random_weapon
                    self.player.weapon = create_random_weapon(self.game.assets, "dagger")

            if not game_over:
                self.player.handle_events(event)

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and not game_over:
                if self.player.weapon.attack() and self.player.weapon.is_ranged:
                    mx,my = pygame.mouse.get_pos()
                    target_x = mx + self.level.camera_x
                    target_y = my + self.level.camera_y
                    projectile = self.player.weapon.spawn_projectile(
                        self.player.rect.center, (target_x,target_y)
                    )
                    self.projectiles.append(projectile)

    def update(self, dt):
        game_over = self.player.hp <= 0 or self.dungeon_complete
        if game_over:
            return

        self.player.update(dt, self.level.wall_hitboxes)
        self.level.update_camera(self.player.rect.center)
        self.enemies.update(dt, self.player.rect, self.level.wall_hitboxes, self.level.grid_matrix)

        if self.player.weapon.should_do_damge():
            sword_rect = self.player.weapon.get_hitbox(self.player.rect, self.player.facing_left)
            push = -self.player.weapon.knockback if self.player.facing_left else self.player.weapon.knockback
            for enemy in self.enemies:
                if sword_rect.colliderect(enemy.rect):
                    damage = self.player.weapon.damage
                    enemy.take_damage(self.player.weapon.damage, push, self.level.wall_hitboxes)
                    self.floating_text.append(
                        Floating_text(
                            enemy.rect.centerx,
                            enemy.rect.top - 12,
                            f"-{damage}",
                            (255,95,95),
                            self.game.assets.fonts["small"],
                            duration = 0.75,
                        )
                    )
                    self.shake_timer = 0.12

        for projectile in self.projectiles[:]:
            projectile.update(dt,self.level.wall_hitboxes)
            if not projectile.alive:
                self.projectiles.remove(projectile)
                continue

            for enemy in self.enemies:
                if projectile.rect.colliderect(enemy.rect):
                    push = projectile.velocity.normalize().x * projectile.knockback if projectile.velocity.length() > 0 else 0
                    enemy.take_damage(projectile.damage, push, self.level.wall_hitboxes)
                    self.floating_text.append(
                        Floating_text(
                            enemy.rect.centerx,
                            enemy.rect.top - 12,
                            f"-{projectile.damage}",
                            projectile.colour,
                            self.game.assets.fonts["small"],
                            duration=0.75,
                        )
                    )
                    self.shake_timer = 0.08
                    projectile.alive = False
                    break

            if not projectile.alive and projectile in self.projectiles:
                self.projectiles.remove(projectile)

        for enemy in self.enemies:
            if self.player.rect.inflate(6, 6).colliderect(enemy.rect):
                self.player.take_damage(enemy.damage)

        for chest in self.chests:
            chest.update(dt)

        self.nearby_weapons_loot = None
        closest_distance = 60
        player_center = pygame.math.Vector2(self.player.rect.center)

        for loot in self.loots[:]:
            loot.update(dt)
            if loot.weapon is not None:
                distance = player_center.distance_to(loot.rect.center)
                if distance < closest_distance:
                    closest_distance = distance
                    self.nearby_weapons_loot = loot
            elif self.player.rect.colliderect(loot.rect):
                loot.apply(self.player, self.game.assets)
                label,colour = LOOT_POPUPS.get(loot.loot_type, ("+Loot", (255,255,255)))
                self.floating_text.append(
                    Floating_text(
                        self.player.rect.centerx,
                        self.player.rect.top - 10,
                        label,
                        colour,
                        self.game.assets.fonts["small"],
                    )
                )
                self.loots.remove(loot)

        for ft in self.floating_text[:]:
            ft.update(dt)
            if ft.finished:
                self.floating_text.remove(ft)

        if self.portal:
            self.portal.update(dt)
            if len(self.enemies) == 0:
                self.portal.is_active = True

            if self.portal.is_active and self.player.rect.colliderect(self.portal.rect):
                next_level = self.level_num + 1
                if os.path.exists(f"data/level_{next_level}.tmx"):
                    self.game.state = DungeonState(self.game, next_level, self.player)
                else:
                    self.dungeon_complete = True

    def draw(self, screen):
        screen.fill((34, 34, 34))
        self.level.draw(screen)

        cam_x = self.level.camera_x
        cam_y = self.level.camera_y

        if self.portal:
            self.portal.draw(screen, cam_x, cam_y)

        for enemy in self.enemies:
            enemy.draw(screen, cam_x, cam_y)

        for loot in self.loots[:]:
            loot.draw(screen, cam_x, cam_y)

        for chest in self.chests:
            chest.draw(screen, cam_x, cam_y)

        if self.nearby_weapons_loot is not None:
            draw_weapon_tooltip(
                screen,
                self.nearby_weapons_loot,
                self.player.weapon,
                self.game.assets.fonts["small"],
                cam_x,
                cam_y,
            )

        for proj in self.projectiles:
            proj.draw(screen, cam_x, cam_y)

        if self.player.hp > 0:
            self.player.draw(screen, cam_x, cam_y)
        self.player.draw_player_hearts(screen)

        for ft in self.floating_text:
            ft.draw(screen, cam_x, cam_y)

        if self.player.hp <= 0 or self.dungeon_complete:
            won = self.dungeon_complete
            title = "ROOM CLEARED" if won else "GAME OVER"
            colour = (90, 230, 120) if won else (235, 70, 70)

            title_surface = self.game.assets.fonts["big"].render(title, False, colour)
            subtitle_surface = self.game.assets.fonts["small"].render(
                "Press R to restart | ESC to return to Lobby", True, "white"
            )
            screen.blit(title_surface, title_surface.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 25)))
            screen.blit(subtitle_surface, subtitle_surface.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 25)))