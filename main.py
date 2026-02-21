import pygame, sys
import constants
from logger import log_state, log_event
import player
from shot import Shot
from asteroid import Asteroid
from asteroidfield import AsteroidField


def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {constants.SCREEN_WIDTH}\nScreen height: {constants.SCREEN_HEIGHT}")
    pygame.init()
    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
    game_clock = pygame.time.Clock()
    dt = 0
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    player.Player.containers = (updatable, drawable)
    player_block = player.Player(x = constants.SCREEN_WIDTH / 2, y= constants.SCREEN_HEIGHT / 2)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    asteroid_field = AsteroidField()
    Shot.containers = {shots, drawable, updatable}
    while True:
        log_state()
        for event in pygame.event.get():
            
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        for draw in  drawable:
            draw.draw(screen)
        updatable.update(dt)
        for asteroid in asteroids:
            for shot in shots:
                if shot.collides_with(asteroid):
                    log_event("asteroid_split")
                    shot.kill()
                    asteroid.split()
            if asteroid.collides_with(player_block):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
           

        dt = game_clock.tick(60) / 1000
        pygame.display.flip()


if __name__ == "__main__":
    main()
