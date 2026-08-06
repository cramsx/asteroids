try:
    from .circleshape import *  # type: ignore[import-not-found]
    from .constants import *  # type: ignore[import-not-found]
except ImportError:
    from circleshape import *  # type: ignore[import-not-found]
    from constants import *  # type: ignore[import-not-found]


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
