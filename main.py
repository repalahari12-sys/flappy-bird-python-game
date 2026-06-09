import pygame
import random
import sys
import os

pygame.init()

# =====================
# SCREEN
# =====================

WIDTH = 400
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird")

clock = pygame.time.Clock()

# =====================
# COLORS
# =====================

SKY = (135, 206, 235)
GREEN = (0, 200, 0)
YELLOW = (255, 255, 0)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BROWN = (139, 69, 19)

# =====================
# FONT
# =====================

font = pygame.font.Font(None, 40)

# =====================
# HIGH SCORE
# =====================

if not os.path.exists("highscore.txt"):
    with open("highscore.txt", "w") as f:
        f.write("0")

with open("highscore.txt", "r") as f:
    high_score = int(f.read())

# =====================
# BIRD
# =====================

bird_x = 100
bird_y = 300

bird_radius = 20

gravity = 0.5
jump_strength = -8
bird_velocity = 0

# =====================
# PIPES
# =====================

pipes = []

pipe_width = 70
pipe_speed = 4
gap_size = 180

SPAWN_PIPE = pygame.USEREVENT
pygame.time.set_timer(SPAWN_PIPE, 1500)

# =====================
# SCORE
# =====================

score = 0
passed_pipes = set()

# =====================
# GAME STATE
# =====================

game_active = True


def create_pipe():

    gap_center = random.randint(180, 420)

    top_pipe = pygame.Rect(
        WIDTH,
        0,
        pipe_width,
        gap_center - gap_size // 2
    )

    bottom_pipe = pygame.Rect(
        WIDTH,
        gap_center + gap_size // 2,
        pipe_width,
        HEIGHT
    )

    return top_pipe, bottom_pipe


def move_pipes():

    for pipe in pipes:
        pipe.x -= pipe_speed


def draw_pipes():

    for pipe in pipes:
        pygame.draw.rect(screen, GREEN, pipe)


def check_collision():

    bird_rect = pygame.Rect(
        bird_x - bird_radius,
        bird_y - bird_radius,
        bird_radius * 2,
        bird_radius * 2
    )

    for pipe in pipes:
        if bird_rect.colliderect(pipe):
            return False

    if bird_y <= 0:
        return False

    if bird_y >= HEIGHT - 80:
        return False

    return True


while True:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_SPACE and game_active:
                bird_velocity = jump_strength

            if event.key == pygame.K_r:

                bird_y = 300
                bird_velocity = 0

                pipes.clear()

                score = 0

                passed_pipes.clear()

                game_active = True

        if event.type == SPAWN_PIPE and game_active:
            pipes.extend(create_pipe())

    # Background
    screen.fill(SKY)

    # Ground
    pygame.draw.rect(
        screen,
        BROWN,
        (0, HEIGHT - 80, WIDTH, 80)
    )

    if game_active:

        # Bird Physics
        bird_velocity += gravity
        bird_y += bird_velocity

        # Move Pipes
        move_pipes()

        # Collision
        game_active = check_collision()

        # Score System
        for pipe in pipes:

            if (
                pipe.x + pipe.width < bird_x
                and id(pipe) not in passed_pipes
            ):

                score += 1
                passed_pipes.add(id(pipe))

        # High Score
        if score > high_score:

            high_score = score

            with open("highscore.txt", "w") as f:
                f.write(str(high_score))

        # Draw Pipes
        draw_pipes()

        # Draw Bird
        pygame.draw.circle(
            screen,
            YELLOW,
            (bird_x, int(bird_y)),
            bird_radius
        )

        # Eye
        pygame.draw.circle(
            screen,
            BLACK,
            (bird_x + 7, int(bird_y) - 5),
            3
        )

        # Score
        score_text = font.render(
            f"Score: {score}",
            True,
            WHITE
        )

        screen.blit(score_text, (10, 10))

        # High Score
        high_text = font.render(
            f"High: {high_score}",
            True,
            WHITE
        )

        screen.blit(high_text, (10, 50))

    else:

        game_over = font.render(
            "GAME OVER",
            True,
            (255, 0, 0)
        )

        restart = font.render(
            "Press R to Restart",
            True,
            WHITE
        )

        score_text = font.render(
            f"Score: {score}",
            True,
            WHITE
        )

        screen.blit(game_over, (90, 220))
        screen.blit(score_text, (140, 280))
        screen.blit(restart, (50, 340))

    pygame.display.update()
    clock.tick(60)