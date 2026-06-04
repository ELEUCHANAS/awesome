import pygame
from circleshape import CircleShape
from constants import *
from logger import log_event
import random
class Asteroid(CircleShape):
    def __init__(self,x: float, y: float, radius: float):
        super().__init__(x,y,radius)
    def split(self):
        self.kill()
        if self.radius == DEBRIS_RADIUS:
            return
        if self.radius <= ASTEROID_MIN_RADIUS:
            log_event("Debris_launched")
            Debris_list=[Asteroid(self.position.x,self.position.y,DEBRIS_RADIUS) for i in range(8)]
            deg=0
            for Debris in Debris_list:
                Debris.velocity = self.velocity.rotate(deg) * 1.5
                deg+=45
        log_event("asteroid_split")
        new_ang=random.uniform(20,50)
        nv1=self.velocity.rotate(new_ang)
        nv2=self.velocity.rotate(-new_ang)
        new_rad=self.radius - ASTEROID_MIN_RADIUS
        AS1 = Asteroid(self.position.x,self.position.y,new_rad)
        AS2 = Asteroid(self.position.x,self.position.y,new_rad)
        AS1.velocity=nv1 * 1.2
        AS2.velocity=nv2 * 1.2
    def draw(self,screen):
        pygame.draw.circle(screen,"white",self.position,self.radius,LINE_WIDTH)
    def update(self, dt):
        self.position+=self.velocity * dt