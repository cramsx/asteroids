from constants import *  # type: ignore[import-not-found]
from circleshape import *  # type: ignore[import-not-found]
from player import *  # type: ignore[import-not-found]
from asteroid import *  # type: ignore[import-not-found]
from asteroidfield import AsteroidField  # type: ignore[import-not-found]
from shot import Shot

from logger import log_state  # type: ignore[import-not-found]
from logger import log_event

import sys
import pygame


def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    Shot.containers = (shots, updatable, drawable)

    p1 = Player((SCREEN_WIDTH / 2), (SCREEN_HEIGHT / 2), PLAYER_RADIUS)
    asteroid_field_object = AsteroidField()

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        dt = clock.tick(60) / 1000
        screen.fill("black")
        for sprite in drawable:
            sprite.draw(screen)
        updatable.update(dt)
        for aster in asteroids:
            if aster.collides_with(p1):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for shoot in shots:
                if aster.collides_with(shoot):
                    log_event("asteroid_shot")
                    #pygame.sprite.Sprite.kill(aster)
                    Asteroid.split(aster)
                    pygame.sprite.Sprite.kill(shoot)
        pygame.display.flip()


if __name__ == "__main__":
    main()
