from shot import Shot
import pygame  # type: ignore[import-not-found]

try:
    from .circleshape import *  # type: ignore[import-not-found]
    from .constants import *  # type: ignore[import-not-found]
except ImportError:
    from circleshape import *  # type: ignore[import-not-found]
    from constants import *  # type: ignore[import-not-found]


class Player(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.shot_cooldown = 0.0

    def triangle(self) -> list[pygame.Vector2]:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def draw (self, screen: pygame.Surface):
        player_triangle = self.triangle()
        pygame.draw.polygon(screen, "white", player_triangle, LINE_WIDTH)

    def rotate (self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt

    def update(self, dt: float) -> None:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a]:
            self.rotate(-1*dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-1*dt)
        if keys[pygame.K_SPACE]:
            if self.shot_cooldown > 0:
                pass
            else:
                self.shoot() 
                self.shot_cooldown = PLAYER_SHOOT_COOLDOWN_SECONDS 
        self.shot_cooldown -= dt      

    def move(self, dt: float) -> None:
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector

    def shoot(self) -> None:
        bullet = Shot(self.position.x, self.position.y)
        base_trajectory = pygame.math.Vector2(0,1) * PLAYER_SHOOT_SPEED
        trajectory = pygame.math.Vector2.rotate(base_trajectory, self.rotation)
        bullet.velocity = trajectory


