import pygame

class Enemy(pygame.sprite.Sprite):
    def __init__(self,x,y,assets,max_hp,speed,damage):
        super().__init__()
        self.assets = assets
        self.idle_frames = self.assets.images["monster_idle"]
        self.run_frames = self.assets.images["monster_run"]
        self.image = self.idle_frames[0]
        self.rect = pygame.Rect(x,y,32,32)
        self.pos =  pygame.math.Vector2(x,y)
        #monster settings
        self.max_hp = max_hp
        self.speed = speed
        self.damage = damage
        self.hp = max_hp

        self.facing_left = False
        self.animation_timer = 0
        self.image_index = 0

    def take_damage(self,amount, knockback_x, wall_hitboxes):
        self.hp = max(0, self.hp - amount)
        test_rect = self.rect.move(knockback_x,0)
        if not any(test_rect.colliderect(w) for w in wall_hitboxes):
            self.pos.x += knockback_x
            self.rect.x = int(self.pos.x)

        if self.hp <= 0:
            self.kill()

    def move_toward_player(self,dt,player_rect,wall_hitboxes):
        direction = pygame.math.Vector2(player_rect.center) - pygame.math.Vector2(self.rect.center)
        distance = direction.length()

        is_moving = False
        if 35<distance<350:
            direction = direction.normalize()
            is_moving = True

            #X-axis things
            old_x = self.pos.x
            self.pos.x += direction.x * self.speed * dt
            self.rect.x = int(self.pos.x)
            for hitbox in wall_hitboxes:
                if self.rect.colliderect(hitbox):
                    self.pos.x = old_x
                    self.rect.x = int(self.pos.x)

            #Y-axis things
            old_y = self.pos.y
            self.pos.y += direction.y * self.speed * dt
            self.rect.y = int(self.pos.y)
            for hitbox in wall_hitboxes:
                if self.rect.colliderect(hitbox):
                    self.pos.y = old_y
                    self.rect.y = int(self.pos.y)

        if player_rect.centerx < self.rect.centerx - 5:
            self.facing_left = True
        elif player_rect.centerx > self.rect.centerx + 5:
            self.facing_left = False

        return is_moving

    def animate(self,dt,is_moving):
        frames = self.run_frames if is_moving else self.idle_frames

        self.animation_timer += dt
        if self.animation_timer >= 0.15:
            self.animation_timer = 0
            self.image_index = (self.image_index+1) % len(frames)

        current_frame = frames[self.image_index]
        if self.facing_left:
            current_frame = pygame.transform.flip(current_frame,True,False)

        self.image = current_frame

    def update(self,dt,player_rect,wall_hitboxes):
        is_moving = self.move_toward_player(dt,player_rect,wall_hitboxes)
        self.animate(dt,is_moving)

    def draw(self,screen,camera_x,camera_y):
        image_rect = self.image.get_rect(midbottom = self.rect.midbottom).move(-camera_x,-camera_y)
        screen.blit(self.image,image_rect)

        hp_bar_width = 50
        hp_bar_height = 10
        hp_bar_x = image_rect.centerx - hp_bar_width // 2 - camera_x
        hp_bar_y = image_rect.top - 10 -camera_y 
        current_width = int(hp_bar_width * (self.hp /self.max_hp))

        pygame.draw.rect(screen,(60,20,20), (hp_bar_x,hp_bar_y,hp_bar_width,hp_bar_height))
        pygame.draw.rect(screen,(200,40,40), (hp_bar_x,hp_bar_y,current_width,hp_bar_height))
        pygame.draw.rect(screen,"black",(hp_bar_x,hp_bar_y,hp_bar_width,hp_bar_height),2)