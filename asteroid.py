from circleshape import CircleShape
import pygame
import random
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(
            screen,
            "white",
            self.position,   # center
            self.radius,
            LINE_WIDTH
        )
                
    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        # This asteroid is always destroyed
        self.kill()

        # If already smallest, stop here
        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        log_event("asteroid_split")

        # Random split angle
        angle = random.uniform(20, 50)

        # New directions
        velocity1 = self.velocity.rotate(angle) * 1.2
        velocity2 = self.velocity.rotate(-angle) * 1.2

        # Smaller asteroid size
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        # Spawn two new asteroids at same position
        asteroid1 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid2 = Asteroid(self.position.x, self.position.y, new_radius)

        asteroid1.velocity = velocity1
        asteroid2.velocity = velocity2