try:
    from .circleshape import *  # type: ignore[import-not-found]
    from .constants import *  # type: ignore[import-not-found]
except ImportError:
    from circleshape import *  # type: ignore[import-not-found]
    from constants import *  # type: ignore[import-not-found]

from logger import log_event
import random


class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        self.x = x
        self.y = y
        self.radius = radius
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, "white", (self.position.x, self.position.y), self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt

    def split(self) -> None:
        pygame.sprite.Sprite.kill(self)
        if self.radius == ASTEROID_MIN_RADIUS:
            return
        else:
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            log_event("asteroid_split")
            dir_offset = random.uniform(20, 50)
            new_asteroid_1 = Asteroid(self.position.x, self.position.y, new_radius)
            new_asteroid_1.velocity = pygame.math.Vector2.rotate(self.velocity, dir_offset) * 1.2    

            new_asteroid_2 = Asteroid(self.position.x, self.position.y, new_radius)
            new_asteroid_2.velocity = self.velocity * 1.2
            new_asteroid_2.velocity = pygame.math.Vector2.rotate(self.velocity, -1 * dir_offset) * 1.2

            return



