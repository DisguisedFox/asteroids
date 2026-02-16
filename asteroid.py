import random
import pygame
from constants import *
from circleshape import CircleShape
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt
    
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return 
        else:
            log_event("asteroid_split")
            random_angle = random.uniform(20, 50)
            asteroid1 = self.velocity.rotate(random_angle)
            asteroid2 = self.velocity.rotate(-random_angle)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            asteroid1_obj = Asteroid(self.position.x, self.position.y, new_radius)
            asteroid2_obj = Asteroid(self.position.x, self.position.y, new_radius)
            asteroid1_obj.velocity = asteroid1 * 1.2
            asteroid2_obj.velocity = asteroid2 * 1.2