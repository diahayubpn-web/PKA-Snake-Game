
import pygame
import sys
import random

from src.ai.bfs import find_path as bfs_find_path
from src.ai.astar import find_path as astar_find_path

pygame.init()

# Ukuran layar
WIDTH = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game - Manual, BFS, A*")
pygame.display.set_caption("Snake Game")

clock = pygame.time.Clock()

# Warna Earth Tone
BACKGROUND = (245, 240, 232)
BOARD_COLOR = (216, 208, 192)
GRID_COLOR = (184, 176, 160)
SNAKE_COLOR = (82, 121, 111)
FOOD_COLOR = (217, 119, 87)
TEXT_COLOR = (38, 50, 56)
BUTTON_COLOR = (82, 121, 111)
BUTTON_HOVER = (65, 100, 91)
OBSTACLE_COLOR = (120, 105, 90)

# Font
title_font = pygame.font.SysFont("Arial", 34)
button_font = pygame.font.SysFont("Arial", 16)
small_font = pygame.font.SysFont("Arial", 15)

# Papan permainan
ROWS = 20
COLS = 20
CELL_SIZE = 20

BOARD_X = 50
BOARD_Y = 110

BOARD_WIDTH = COLS * CELL_SIZE
BOARD_HEIGHT = ROWS * CELL_SIZE

# Penghalang pada papan permainan
OBSTACLES = {
    # Bagian atas
    (3, 3), (3, 4), (3, 5),
    (3, 8), (3, 9), (3, 10),
    (3, 14), (3, 15), (3, 16),

    # Bagian tengah atas
    (6, 2), (6, 3), (6, 4),
    (6, 7), (6, 8), (6, 9),
    (6, 12), (6, 13), (6, 14),

    # Bagian tengah
    (9, 5), (9, 6), (9, 7),
    (9, 12), (9, 13), (9, 14),

    # Bagian tengah bawah
    (12, 2), (12, 3), (12, 4),
    (12, 8), (12, 9), (12, 10),
    (12, 15), (12, 16), (12, 17),

    # Bagian bawah
    (15, 5), (15, 6), (15, 7),
    (15, 12), (15, 13), (15, 14),

    # Bagian paling bawah
    (17, 2), (17, 3), (17, 4),
    (17, 9), (17, 10), (17, 11),
    (17, 15), (17, 16), (17, 17)
}

# Status permainan
running = True
state = "MENU"
mode = ""
score = 0
game_over = False

# Ular dan makanan
snake = [(10, 10), (10, 9), (10, 8)]
direction = (0, 1)
next_direction = direction
food = (5, 5)

move_timer = 0
MOVE_DELAY = 200

# Menyimpan jalur AI
ai_path = []
ai_path_index = 1

# Tombol menu
buttons = {
    "Player Mode": pygame.Rect(303, 237, 195, 46),
    "AI Mode": pygame.Rect(303, 307, 195, 46),
    "Settings": pygame.Rect(303, 377, 195, 46),
    "Quit": pygame.Rect(303, 447, 195, 46)
}

ai_buttons = {
    "BFS": pygame.Rect(303, 270, 195, 46),
    "A*": pygame.Rect(303, 340, 195, 46),
    "Back": pygame.Rect(303, 410, 195, 46)
}

back_button = pygame.Rect(303, 410, 195, 46)


def draw_text(text, font, color, center):
    image = font.render(text, True, color)
    rect = image.get_rect(center=center)
    screen.blit(image, rect)


def draw_button(text, rect):
    color = BUTTON_HOVER if rect.collidepoint(
        pygame.mouse.get_pos()
    ) else BUTTON_COLOR

    pygame.draw.rect(screen, color, rect)
    pygame.draw.rect(screen, GRID_COLOR, rect, 1)

    draw_text(text, button_font, BACKGROUND, rect.center)


def draw_panel():
    pygame.draw.rect(
        screen,
        BOARD_COLOR,
        pygame.Rect(200, 135, 395, 395)
    )

    pygame.draw.rect(
        screen,
        GRID_COLOR,
        pygame.Rect(200, 135, 395, 395),
        1
    )


def draw_menu():
    screen.fill(BACKGROUND)
    draw_panel()

    draw_text(
        "SNAKE GAME",
        title_font,
        FOOD_COLOR,
        (WIDTH // 2, 179)
    )

    for name, rect in buttons.items():
        draw_button(name, rect)

    draw_text(
        "Click a button to start",
        button_font,
        TEXT_COLOR,
        (WIDTH // 2, 510)
    )


def draw_ai_menu():
    screen.fill(BACKGROUND)
    draw_panel()

    draw_text(
        "AI MODE",
        title_font,
        FOOD_COLOR,
        (WIDTH // 2, 185)
    )

    for name, rect in ai_buttons.items():
        draw_button(name, rect)


def draw_settings():
    screen.fill(BACKGROUND)
    draw_panel()

    draw_text(
        "SETTINGS",
        title_font,
        FOOD_COLOR,
        (WIDTH // 2, 185)
    )

    draw_text(
        "Game Controls",
        button_font,
        TEXT_COLOR,
        (WIDTH // 2, 275)
    )

    draw_text(
        "Arrow Keys : Move Snake",
        small_font,
        TEXT_COLOR,
        (WIDTH // 2, 315)
    )

    draw_text(
        "ESC : Back to Menu",
        small_font,
        TEXT_COLOR,
        (WIDTH // 2, 345)
    )

    draw_button("Back", back_button)


def reset_game():
    global snake, direction, next_direction
    global food, score, game_over, move_timer
    global ai_path, ai_path_index

    snake = [(10, 10), (10, 9), (10, 8)]
    direction = (0, 1)
    next_direction = direction

    food = new_food()
    score = 0
    game_over = False
    move_timer = 0

    ai_path = []
    ai_path_index = 1


def new_food():
    empty_cells = [
        (row, col)
        for row in range(ROWS)
        for col in range(COLS)
        if (row, col) not in snake and (row, col) not in OBSTACLES
    ]

    if not empty_cells:
        return None

    return random.choice(empty_cells)


def get_ai_path():
    start = snake[0]
    goal = food

    if goal is None:
        return None

    # Rintangan permanen dan tubuh ular menjadi area yang tidak boleh dilewati.
    # Kepala tidak dimasukkan karena merupakan titik awal.
    # Ekor dikecualikan karena akan berpindah saat ular bergerak.
    blocked_cells = set(OBSTACLES) | set(snake[1:-1])

    if mode == "BFS":
        result = bfs_find_path(
            start,
            goal,
            blocked_cells,
            (ROWS, COLS)
        )
        return result["path"]

    elif mode == "A*":
        path, metrics = astar_find_path(
            start,
            goal,
            blocked_cells,
            (ROWS, COLS)
        )
        return path

    return None


def move_snake():
    global snake, food, score, game_over, direction

    direction = next_direction

    head_row, head_col = snake[0]

    new_head = (
        head_row + direction[0],
        head_col + direction[1]
    )

    will_eat = new_head == food

    body = snake if will_eat else snake[:-1]

    # Periksa tabrakan
    if (
        new_head[0] < 0
        or new_head[0] >= ROWS
        or new_head[1] < 0
        or new_head[1] >= COLS
        or new_head in body
        or new_head in OBSTACLES
    ):
        game_over = True
        return

    snake.insert(0, new_head)

    if will_eat:
        score += 1
        food = new_food()

        if food is None:
            game_over = True
    else:
        snake.pop()


def move_ai():
    global direction, next_direction, ai_path, ai_path_index, game_over

    # Hitung ulang jalur setiap langkah agar memperhitungkan posisi tubuh ular terbaru.
    ai_path = get_ai_path()
    ai_path_index = 1

    # Jika tidak ada jalur menuju makanan, permainan berakhir.
    if not ai_path or len(ai_path) < 2:
        game_over = True
        return

    current_head = snake[0]
    next_position = ai_path[1]

    direction = (
        next_position[0] - current_head[0],
        next_position[1] - current_head[1]
    )
    next_direction = direction

    move_snake()


def draw_game():
    screen.fill(BACKGROUND)

    # Informasi permainan
    draw_text(
        "SNAKE GAME",
        title_font,
        FOOD_COLOR,
        (WIDTH // 2, 35)
    )

    draw_text(
        "Mode: " + mode,
        button_font,
        TEXT_COLOR,
        (150, 80)
    )

    draw_text(
        "Score: " + str(score),
        button_font,
        TEXT_COLOR,
        (350, 80)
    )

    # Papan permainan
    pygame.draw.rect(
        screen,
        BOARD_COLOR,
        (BOARD_X, BOARD_Y, BOARD_WIDTH, BOARD_HEIGHT)
    )

    # Garis papan
    for row in range(ROWS + 1):
        y = BOARD_Y + row * CELL_SIZE

        pygame.draw.line(
            screen,
            GRID_COLOR,
            (BOARD_X, y),
            (BOARD_X + BOARD_WIDTH, y)
        )

    for col in range(COLS + 1):
        x = BOARD_X + col * CELL_SIZE

        pygame.draw.line(
            screen,
            GRID_COLOR,
            (x, BOARD_Y),
            (x, BOARD_Y + BOARD_HEIGHT)
        )

    # Menggambar penghalang
    for obstacle in OBSTACLES:
        row, col = obstacle
        x = BOARD_X + col * CELL_SIZE
        y = BOARD_Y + row * CELL_SIZE

        pygame.draw.rect(
            screen,
            OBSTACLE_COLOR,
            (x + 2, y + 2, CELL_SIZE - 4, CELL_SIZE - 4),
            border_radius=3
        )

    # Menggambar ular
    for part in snake:
        row, col = part

        x = BOARD_X + col * CELL_SIZE
        y = BOARD_Y + row * CELL_SIZE

        pygame.draw.rect(
            screen,
            SNAKE_COLOR,
            (x + 2, y + 2, CELL_SIZE - 4, CELL_SIZE - 4),
            border_radius=4
        )

    # Menggambar makanan
    if food is not None:
        food_row, food_col = food

        food_x = BOARD_X + food_col * CELL_SIZE
        food_y = BOARD_Y + food_row * CELL_SIZE

        pygame.draw.circle(
            screen,
            FOOD_COLOR,
            (
                food_x + CELL_SIZE // 2,
                food_y + CELL_SIZE // 2
            ),
            CELL_SIZE // 2 - 3
        )

    # Informasi bawah
    if game_over:
        draw_text(
            "GAME OVER - Press R to Restart",
            button_font,
            FOOD_COLOR,
            (WIDTH // 2, 545)
        )
    else:
        draw_text(
            "Arrow Keys: Move | ESC: Menu",
            small_font,
            TEXT_COLOR,
            (WIDTH // 2, 545)
        )


def main():
    global running, state, mode, next_direction, move_timer

    print("Snake Game sedang dijalankan...", flush=True)

    # Loop utama
    while running:

        delta_time = clock.tick(60)

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:

                mouse_pos = event.pos

                if state == "MENU":

                    if buttons["Player Mode"].collidepoint(mouse_pos):
                        mode = "Manual"
                        reset_game()
                        state = "PLAYING"

                    elif buttons["AI Mode"].collidepoint(mouse_pos):
                        state = "AI_MENU"

                    elif buttons["Settings"].collidepoint(mouse_pos):
                        state = "SETTINGS"

                    elif buttons["Quit"].collidepoint(mouse_pos):
                        running = False

                elif state == "AI_MENU":

                    if ai_buttons["BFS"].collidepoint(mouse_pos):
                        mode = "BFS"
                        reset_game()
                        state = "PLAYING"

                    elif ai_buttons["A*"].collidepoint(mouse_pos):
                        mode = "A*"
                        reset_game()
                        state = "PLAYING"

                    elif ai_buttons["Back"].collidepoint(mouse_pos):
                        state = "MENU"

                elif state == "SETTINGS":

                    if back_button.collidepoint(mouse_pos):
                        state = "MENU"

            elif event.type == pygame.KEYDOWN:

                if event.key == pygame.K_ESCAPE:
                    state = "MENU"

                elif state == "PLAYING" and not game_over:

                    if mode == "Manual":

                        if event.key == pygame.K_UP and direction != (1, 0):
                            next_direction = (-1, 0)

                        elif event.key == pygame.K_DOWN and direction != (-1, 0):
                            next_direction = (1, 0)

                        elif event.key == pygame.K_LEFT and direction != (0, 1):
                            next_direction = (0, -1)

                        elif event.key == pygame.K_RIGHT and direction != (0, -1):
                            next_direction = (0, 1)

                elif state == "PLAYING" and game_over:

                    if event.key == pygame.K_r:
                        reset_game()

        # Pergerakan ular
        if state == "PLAYING" and not game_over:
            move_timer += delta_time

            if move_timer >= MOVE_DELAY:

                if mode == "Manual":
                    move_snake()

                elif mode in ("BFS", "A*"):
                    move_ai()

                move_timer = 0

        # Tampilan
        if state == "MENU":
            draw_menu()

        elif state == "AI_MENU":
            draw_ai_menu()

        elif state == "SETTINGS":
            draw_settings()

        elif state == "PLAYING":
            draw_game()

        pygame.display.update()


    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
