
import pygame
import sys
import random

from src.ai.bfs import find_path as bfs_find_path
from src.ai.astar import find_path as astar_find_path

pygame.init()

# Ukuran layar
WIDTH = 1100
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

# Load background menu
BACKGROUND_IMAGE = pygame.image.load(
    "assets/images/menu_bg.jpg"
).convert()

BACKGROUND_IMAGE = pygame.transform.scale(
    BACKGROUND_IMAGE, (WIDTH, HEIGHT)
)

clock = pygame.time.Clock()

# Warna Earth Tone
# Warna Tema Rumput
BACKGROUND = (225, 240, 210)
BOARD_COLOR = (190, 220, 160)
GRID_COLOR = (160, 195, 135)
SNAKE_COLOR = (35, 100, 55)
FOOD_COLOR = (255, 190, 60)
TEXT_COLOR = (35, 65, 40)
BUTTON_COLOR = (55, 125, 65)
BUTTON_HOVER = (40, 100, 50)
OBSTACLE_COLOR = (105, 75, 45)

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
    (3, 3),

    # Bagian tengah
    (9, 5), (9, 7),

    # Bagian bawah
    (15, 6), (15, 7),
    (15, 12), (15, 14),

    # Bagian paling bawah
    (17, 2), (17, 3),
    (17, 15)
}

# Posisi makanan khusus mode AI
AI_FOOD_POSITIONS = [
    (5, 5),
    (5, 15),
    (10, 18),
    (16, 10),
    (18, 18)
]

ai_food_index = 0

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
MOVE_DELAY = 500

# Menyimpan jalur dan hasil pengukuran AI
ai_path = []
ai_path_index = 1
ai_metrics = {}

# Tombol menu
buttons = {
    "Player Mode": pygame.Rect(452, 237, 195, 46),
    "AI Mode": pygame.Rect(452, 307, 195, 46),
    "Settings": pygame.Rect(452, 377, 195, 46),
    "Quit": pygame.Rect(452, 447, 195, 46)
}

ai_buttons = {
    "BFS": pygame.Rect(452, 270, 195, 46),
    "A*": pygame.Rect(452, 340, 195, 46),
    "Back": pygame.Rect(452, 410, 195, 46)
}

back_button = pygame.Rect(452, 410, 195, 46)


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
        pygame.Rect(352, 135, 395, 395)
    )

    pygame.draw.rect(
        screen,
        GRID_COLOR,
        pygame.Rect(352, 135, 395, 395),
        1
    )


def draw_menu():
    screen.blit(BACKGROUND_IMAGE, (0, 0))
    draw_panel()

    draw_text(
    "SNAKE GAME",
    title_font,
    (0, 0, 0),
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
    screen.blit(BACKGROUND_IMAGE, (0, 0))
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
    global ai_path, ai_path_index, ai_food_index

    snake = [(10, 10), (10, 9), (10, 8)]
    direction = (0, 1)
    next_direction = direction

    score = 0
    game_over = False
    move_timer = 0

    ai_food_index = 0

    if mode in ("BFS", "A*"):
        food = AI_FOOD_POSITIONS[ai_food_index]
    else:
        food = new_food()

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
    global ai_metrics

    start = snake[0]
    goal = food

    if goal is None:
        ai_metrics = {}
        return None

    blocked_cells = set(OBSTACLES) | set(snake[1:-1])

    if mode == "BFS":
        result = bfs_find_path(
            start, goal, blocked_cells, (ROWS, COLS)
        )

        ai_metrics = {
            "elapsed_time": result["elapsed_time"],
            "explored_nodes": result["explored_nodes"],
            "path_length": result["path_length"],
            "success": result["success"]
        }

        return result["path"]

    elif mode == "A*":
        path, metrics = astar_find_path(
            start, goal, blocked_cells, (ROWS, COLS)
        )

        ai_metrics = metrics.copy()
        return path

    ai_metrics = {}
    return None



def move_snake():
    global snake, food, score, game_over, direction
    global ai_food_index

    direction = next_direction

    head_row, head_col = snake[0]

    new_head = (
        head_row + direction[0],
        head_col + direction[1]
    )

    will_eat = new_head == food

    # Periksa tabrakan
    body = snake if will_eat else snake[:-1]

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

        if mode in ("BFS", "A*"):
            ai_food_index += 1

            if ai_food_index >= len(AI_FOOD_POSITIONS):
                food = None
                game_over = True
            else:
                food = AI_FOOD_POSITIONS[ai_food_index]
        else:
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

def draw_ai_metrics():
    panel_x = 550
    panel_y = 150
    panel_width = 480
    panel_height = 250

    # Latar panel
    pygame.draw.rect(
        screen,
        BOARD_COLOR,
        (panel_x, panel_y, panel_width, panel_height),
        border_radius=12
    )

    # Judul panel
    draw_text(
        mode + " PERFORMANCE",
        title_font,
        TEXT_COLOR,
        (panel_x + panel_width // 2, panel_y + 35)
    )

    # Data pengukuran
    metrics = [
        ("Time", str(round(ai_metrics.get("elapsed_time", 0), 3)) + " ms"),
        ("Explored Nodes", str(ai_metrics.get("explored_nodes", 0))),
        ("Path Length", str(ai_metrics.get("path_length", 0))),
        (
            "Status",
            "Success" if ai_metrics.get("success", False) else "Failed"
        )
    ]

    for i, (label, value) in enumerate(metrics):
        y = panel_y + 90 + i * 38

        draw_text(
            label + ":",
            button_font,
            TEXT_COLOR,
            (panel_x + 120, y)
        )

        draw_text(
            value,
            button_font,
            TEXT_COLOR,
            (panel_x + 350, y)
        )

def draw_game():
    screen.fill(BACKGROUND)

    # Informasi permainan
    draw_text(
        "SNAKE GAME",
        title_font,
        FOOD_COLOR,
        (BOARD_X + BOARD_WIDTH // 2, 35)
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
            (BOARD_X + BOARD_WIDTH // 2, 545)
        )
    else:
        draw_text(
            "Arrow Keys: Move | ESC: Menu",
            small_font,
            TEXT_COLOR,
            (BOARD_X + BOARD_WIDTH // 2, 545)
        )
        
    # Menampilkan statistik jika menggunakan AI
    if mode in ["BFS", "A*"]:
        draw_ai_metrics()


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
