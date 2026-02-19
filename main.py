import pygame
import constants
from logger import log_state
import player

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {constants.SCREEN_WIDTH}\nScreen height: {constants.SCREEN_HEIGHT}")
    pygame.init()
    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
    game_clock = pygame.time.Clock()
    player_block = player.Player(x = constants.SCREEN_WIDTH / 2, y= constants.SCREEN_HEIGHT / 2)
    dt = 0
    while True:
        log_state()
        for event in pygame.event.get():
            
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        player_block.draw(screen)

        dt = game_clock.tick(60) / 1000
        pygame.display.flip()


if __name__ == "__main__":
    main()
