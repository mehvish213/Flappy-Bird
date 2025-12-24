import pygame
import random
import sys

pygame.init()

# Screen
WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")
clock = pygame.time.Clock()

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)

# Snake settings
snake_size = 20
snake_speed = 10

def draw_snake(snake_list):
    for x, y in snake_list:
        pygame.draw.rect(screen, GREEN, [x, y, snake_size, snake_size])


def main():
    game_over = False
    game_close = False

    x = WIDTH // 2
    y = HEIGHT // 2
    dx = 0
    dy = 0

    snake_list = []
    snake_length = 1

    food_x = round(random.randrange(0, WIDTH - snake_size) / 20) * 20
    food_y = round(random.randrange(0, HEIGHT - snake_size) / 20) * 20

    while not game_over:
        while game_close:
            screen.fill(BLACK)
            font = pygame.font.SysFont(None, 35)
            msg = font.render("Game Over! Press C to Play Again or Q to Quit", True, WHITE)
            screen.blit(msg, [20, HEIGHT // 2])
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False
                    if event.key == pygame.K_c:
                        main()
                if event.type == pygame.QUIT:
                    game_over = True
                    game_close = False

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    dx = -snake_size
                    dy = 0
                elif event.key == pygame.K_RIGHT:
                    dx = snake_size
                    dy = 0
                elif event.key == pygame.K_UP:
                    dy = -snake_size
                    dx = 0
                elif event.key == pygame.K_DOWN:
                    dy = snake_size
                    dx = 0

        x += dx
        y += dy

        if x < 0 or x >= WIDTH or y < 0 or y >= HEIGHT:
            game_close = True

        screen.fill(BLACK)
        pygame.draw.rect(screen, RED, [food_x, food_y, snake_size, snake_size])

        snake_head = [x, y]
        snake_list.append(snake_head)

        if len(snake_list) > snake_length:
            del snake_list[0]

        # Collision with itself
        for segment in snake_list[:-1]:
            if segment == snake_head:
                game_close = True

        draw_snake(snake_list)
        pygame.display.update()

        # Food eat
        if x == food_x and y == food_y:
            food_x = round(random.randrange(0, WIDTH - snake_size) / 20) * 20
            food_y = round(random.randrange(0, HEIGHT - snake_size) / 20) * 20
            snake_length += 1

        clock.tick(snake_speed)

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
