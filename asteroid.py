import pygame
import random
from circleshape import CircleShape
from logger import log_event
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", (self.position.x, self.position.y), self.radius, LINE_WIDTH)

    def update(self, delta_time):
        self.position += self.velocity * delta_time

    def split(self):
        old_radius = self.radius
        old_velocity_vector = self.velocity
        old_position = self.position
        self.kill()

        if old_radius <= ASTEROID_MIN_RADIUS:
            pass
        else:
            log_event("asteroid_split")
            new_radius = old_radius - ASTEROID_MIN_RADIUS
            asteroid1 = Asteroid(old_position.x, old_position.y, new_radius)
            asteroid2 = Asteroid(old_position.x, old_position.y, new_radius)

            random_angel = random.uniform(20, 50)
            new_asteroid_rotation1 = old_velocity_vector.rotate(random_angel)
            asteroid1.velocity = new_asteroid_rotation1 * 1.2

            new_asteroid_rotation2 = old_velocity_vector.rotate(random_angel * -1)
            asteroid2.velocity = new_asteroid_rotation2 * 1.2
