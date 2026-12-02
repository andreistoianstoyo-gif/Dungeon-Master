import pygame
from entities.weapon import Weapon

class Player(pygame.sprite.Sprite):
    def __init__(self,x,y,assets):
        super().__init__()
        self.assets =  assets

        self.idle_frames =  self.assets.images["knight_idle"]
        self.run_frames =  self.assets.images["knight_run"]
        self.heart_full =  self.assets.images["heart_full"]
        self.heart_half = self.assets.images["heart_half"]
        self.heart_empty =  self.assets.images["heart_empty"]

        self.image = self.idle_frames[0]
        self.rect =  pygame.Rect(x,y,32,32)

        self.pos = pygame.math.Vector2(x,y)
        self.speed = 300

        #player settings
        self.hp = 6
        self.max_hp = 6
        self.facing_left = False
        self.shift_lock = False
        self.invulnerability_timer = 0
        self.animation_timer = 0
        self.base_speed = 300
        self.coins = 0
        self.effect_timer = 0
        self.image_index = 0

        self.cooldown = 0.5
        self.reach = 100
        self.knockback = 30
        self.damage = 100
        self.weapon = Weapon(self.assets.images["sword"],self.damage,self.knockback,self.cooldown,self.reach)
        

    def handle_events(self,event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LSHIFT:
                self.shift_lock = not self.shift_lock
            

    def take_damage(self,amount):
        if self.invulnerability_timer <= 0:
            self.hp = max(0,self.hp - amount)
            self.invulnerability_timer = 1.0

    def move(self,dt,wall_hitboxes):
        keys = pygame.key.get_pressed()
        direction = pygame.math.Vector2(0,0)

        if keys[pygame.K_d]:
            direction.x += 1
            if not self.shift_lock:
                self.facing_left = False

        if keys[pygame.K_a]:
            direction.x -= 1
            if not self.shift_lock:
                self.facing_left = True

        if keys[pygame.K_w]:
            direction.y -= 1
        if keys[pygame.K_s]:
            direction.y += 1

        if direction.length() > 0:
            direction = direction.normalize()

        #X-things
        old_x = self.pos.x
        self.pos.x += direction.x * self.speed * dt
        self.rect.x = int(self.pos.x)
        for hitbox in wall_hitboxes:
            if self.rect.colliderect(hitbox):
                self.pos.x = old_x
                self.rect.x = int(self.pos.x)

        #Y-things
        old_y = self.pos.y
        self.pos.y += direction.y * self.speed * dt
        self.rect.y = int(self.pos.y)
        for hitbox in wall_hitboxes:
            if self.rect.colliderect(hitbox):
                self.pos.y = old_y
                self.rect.y = int(self.pos.y)

    def update(self,dt,wall_hitboxes):
        self.invulnerability_timer = max(0,self.invulnerability_timer - dt)
        is_moving = (
            pygame.key.get_pressed()[pygame.K_a]
            or pygame.key.get_pressed()[pygame.K_w]
            or pygame.key.get_pressed()[pygame.K_s]
            or pygame.key.get_pressed()[pygame.K_d]
        )
        self.move(dt,wall_hitboxes)
        self.animate(dt,is_moving)
        self.weapon.update(dt)
        self.effect_timer = max(0,self.effect_timer - dt)
        self.speed = self.base_speed + 120 if self.effect_timer > 0 else self.base_speed

    def animate(self,dt,is_moving):
        frames = self.run_frames if is_moving else self.idle_frames

        self.animation_timer += dt
        if self.animation_timer >=0.15:
            self.animation_timer = 0
            self.image_index = (self.image_index + 1) % len(frames)

        current_frame = frames[self.image_index]
        if self.facing_left:
            current_frame = pygame.transform.flip(current_frame, True, False)

        self.image = current_frame

    def draw_player_hearts(self,screen):
        total_hearts = self.max_hp // 2
        for i in range(total_hearts):
            x = 20 + i * 32
            y = 18
            heart_hp =  self.hp - i * 2

            if heart_hp >= 2:
                screen.blit(self.heart_full,(x,y))
            elif heart_hp == 1:
                screen.blit(self.heart_half,(x,y))
            else:
                screen.blit(self.heart_empty,(x,y))   

    def draw(self,screen,camera_x,camera_y):
        image_rect = self.image.get_rect(midbottom = self.rect.midbottom)
        if self.invulnerability_timer <= 0 or int(self.invulnerability_timer * 15) % 2 == 0:
            screen.blit(self.image,image_rect.move(-camera_x,-camera_y))
        self.weapon.draw(screen, self.rect, self.facing_left, camera_x, camera_y)
        
