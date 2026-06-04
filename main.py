from constants import SCREEN_WIDTH,SCREEN_HEIGHT
import pygame
from logger import log_state
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
from logger import log_event
def main():
    print("Starting Asteroids with pygame version:",pygame.version.ver)
    print("Screen width:",SCREEN_WIDTH,"\nScreen height:",SCREEN_HEIGHT)
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids,updatable,drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots,updatable,drawable)
    P = Player(SCREEN_WIDTH / 2,SCREEN_HEIGHT / 2)
    AF = AsteroidField()
    pygame.init()
    font_GameOver = pygame.font.Font(None, 96)
    font_Retry = pygame.font.Font(None, 36)
    GameOver_text = font_GameOver.render("Game Over!", True, "white")
    Retry_text = font_Retry.render("Press R to play again", True, "white")
    game_over_rect = GameOver_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
    retry_rect = Retry_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 75))
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clk = pygame.time.Clock()
    dt = 0.0
    while True:
        game_over = True
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        for i in drawable:
            i.draw(screen)
        updatable.update(dt)
        for asteroid in asteroids:
            if asteroid.collides_with(P):
                log_event("player_hit")
                for i in updatable:
                    i.kill()
                while game_over:
                    for event in pygame.event.get():
                        if event.type == pygame.QUIT:
                            return
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_r:
                                game_over=False
                    screen.fill("black")
                    screen.blit(GameOver_text, game_over_rect)
                    screen.blit(Retry_text, retry_rect)
                    pygame.display.flip()
                    dt=clk.tick(60)/1000
                P = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
                AF = AsteroidField()
        for asteroid in asteroids:
            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    shot.kill()
                    asteroid.split()
        pygame.display.flip()
        dt=clk.tick(60)/1000
if __name__ == "__main__":
    main()
