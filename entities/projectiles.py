import pygame

class Projectile:
    def __init__(self,x,y,target_x,target_y,image,speed,damage,knockback,colour,rotate=True,lifetime=1.2):
        self.pos = pygame.math.Vector2(x,y)
        self.damage = damage
        self.knockback = knockback
        self.colour = colour
        self.rotate = rotate
        self.lifetime = lifetime
        self.alive = True

        self.frames = image if isinstance(image,list) else [image]
        self.frame_index = 0
        self.animation_timer = 0.0

        direction = pygame.math.Vector2(target_x - x,target_y - y)
        if direction.length() > 0:
            direction = direction.normalize()
        else:
            direction = pygame.math.Vector2(1,0)

        self.velocity = direction * speed
        self.angle = pygame.math.Vector2(1,0).angle_to(direction)

        self.rect = self.frames[0].get_rect(center = (int(self.pos.x), int(self.pos.y)))

    def update(self,dt,wall_hitboxes):
        self.pos += self.velocity * dt
        self.rect.center = (int(self.pos.x),int(self.pos.y))

        self.animation_timer += dt
        if self.animation_timer >= 0.08:
            self.animation_timer = 0.0
            self.frame_index = (self.frame_index + 1) % len(self.frames)

        self.lifetime -= dt
        if self.lifetime <= 0 or any (self.rect.colliderect(w) for w in wall_hitboxes):
            self.alive = False

    def draw(self,screen,camera_x, camera_y):
        current_image = self.frames[self.frame_index]
        if self.rotate:
            current_image = pygame.transform.rotate(current_image, -self.angle-90)

        image_rect = current_image.get_rect(center=(int(self.pos.x - camera_x), int(self.pos.y - camera_y)))
        screen.blit(current_image, image_rect)