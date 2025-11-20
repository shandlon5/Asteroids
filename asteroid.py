import pygame
import logger
import random
from constants import PLAYER_RADIUS, ASTEROID_MIN_RADIUS, LINE_WIDTH, PLAYER_TURN_SPEED, PLAYER_SPEED
from circleshape import CircleShape

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
         pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position = self.position + (self.velocity * dt)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            logger.log_event("asteroid_split")
            angle = random.uniform(20, 50)
            newvelo = self.velocity.rotate(angle)
            newvelotwo = self.velocity.rotate(-angle)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            asteroida = Asteroid(self.position.x, self.position.y, new_radius)
            asteroidb = Asteroid(self.position.x, self.position.y, new_radius)
            asteroida.velocity = newvelo * 1.2
            asteroidb.velocity = newvelotwo * 1.2