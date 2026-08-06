import unittest
from unittest.mock import patch

import pygame

from asteroid import Asteroid
from asteroidfield import AsteroidField


class AsteroidTests(unittest.TestCase):
    def test_draw_uses_position_not_stale_xy(self) -> None:
        asteroid = Asteroid(0, 0, 10)
        asteroid.x = 0
        asteroid.y = 0
        asteroid.position = pygame.Vector2(42, 84)

        with patch("pygame.draw.circle") as draw_circle:
            asteroid.draw(object())

        self.assertEqual(draw_circle.call_args.args[2], (42, 84))

    def test_spawned_asteroids_are_added_to_groups_and_move(self) -> None:
        updatable = pygame.sprite.Group()
        drawable = pygame.sprite.Group()
        Asteroid.containers = (updatable, drawable)
        AsteroidField.containers = (updatable,)
        field = AsteroidField()

        field.spawn(
            20,
            pygame.Vector2(100, 100),
            pygame.Vector2(10, 0),
        )

        asteroid = next(sprite for sprite in updatable if isinstance(sprite, Asteroid))
        self.assertIsInstance(asteroid, Asteroid)
        self.assertEqual(len(drawable), 1)
        asteroid.update(1.0)
        self.assertEqual(asteroid.position.x, 110.0)


if __name__ == "__main__":
    unittest.main()
