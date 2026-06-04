import pygame
from circleshape import CircleShape
from shot import Shot
from constants import *
class Player(CircleShape):
    def __init__(self,x,y):
        super().__init__(x,y,PLAYER_RADIUS)
        self.rotation=0
        self.shot_cooldown=0
    # in the Player class
    def triangle(self) -> list[pygame.Vector2]:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    def draw(self, screen):
        pygame.draw.polygon(screen,"white",self.triangle(),LINE_WIDTH)
    def rotate(self,dt):
        self.rotation+=PLAYER_TURN_SPEED * dt
    def move(self,dt):
        u=pygame.Vector2(0,1)
        ru=pygame.Vector2.rotate(u,self.rotation)
        new_ru=ru * PLAYER_SPEED * dt
        self.position+=new_ru
    def shoot(self):
        if self.shot_cooldown <= 0:
            shot=Shot(self.position.x,self.position.y)
            u=pygame.Vector2(0,1)
            ru=u.rotate(self.rotation)
            shot.velocity=PLAYER_SHOOT_SPEED * ru
            self.shot_cooldown=PLAYER_SHOOT_COOLDOWN_SECONDS
    def update(self, dt):
        self.shot_cooldown-=dt
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        if keys[pygame.K_SPACE]:
            self.shoot()

    