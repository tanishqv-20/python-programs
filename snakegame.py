import pygame
import random

pygame.init()

width = 600
height = 400
box = 20

screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Snake Game by Ansh")

clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 30)

green = (0, 255, 0)
red = (255, 50, 50)
black = (0, 0, 0)
white = (255, 255, 255)

def game():
    snake = [[100, 100]]
    direction = "RIGHT"
    food = [random.randrange(0, width, box),
            random.randrange(0, height, box)]
    score = 0
    running = True

    while running:
        clock.tick(10)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and direction != "DOWN":
                    direction = "UP"
                elif event.key == pygame.K_DOWN and direction != "UP":
                    direction = "DOWN"
                elif event.key == pygame.K_LEFT and direction != "RIGHT":
                    direction = "LEFT"
                elif event.key == pygame.K_RIGHT and direction != "LEFT":
                    direction = "RIGHT"

        head = snake[0].copy()

        if direction == "UP":
            head[1] -= box
        elif direction == "DOWN":
            head[1] += box
        elif direction == "LEFT":
            head[0] -= box
        elif direction == "RIGHT":
            head[0] += box

        eating = head == food

        if (head[0] < 0 or head[0] >= width or
            head[1] < 0 or head[1] >= height or
            head in (snake if eating else snake[:-1])):
            running = False
            break

        snake.insert(0, head)

        if eating:
            score += 10
            empty = [
                [x, y]
                for x in range(0, width, box)
                for y in range(0, height, box)
                if [x, y] not in snake
            ]
            if not empty:
                running = False
                break
            food = random.choice(empty)
        else:
            snake.pop()

        screen.fill(black)

        for part in snake:
            pygame.draw.rect(screen, green,
                             (part[0], part[1], box-2, box-2))

        pygame.draw.rect(screen, red,
                         (food[0], food[1], box, box))

        text = font.render(f"Score: {score}", True, white)
        screen.blit(text, (10, 10))

        pygame.display.update()

    screen.fill(black)

    over = font.render("GAME OVER!", True, red)
    points = font.render(f"Your Score: {score}", True, white)
    restart = font.render("Press R to Restart", True, green)

    screen.blit(over, (200, 120))
    screen.blit(points, (190, 170))
    screen.blit(restart, (160, 220))

    pygame.display.update()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    return True

        clock.tick(15)


while game():
    pass

pygame.quit()