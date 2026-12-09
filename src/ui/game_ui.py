"""
Snake Pathfinder - UI BFS vs A* (Alur Bergantian 1-per-1 + Replay 2 Layar)
1. Layar 1 - Menu Start: Judul "SNAKE GAME", ikon ular pixel, tombol START.
2. Layar 2 - Pilih Algoritma + Pengaturan: BFS & A*, Jumlah Makanan, Jumlah Rintangan, NEXT.
3. Layar 3 - Papan Permainan:
   - Papan dimulai bersih (hanya ular). Pemain menaruh sendiri Makanan & Dinding.
   - BFS berjalan menghabiskan makanan sesuai urutan nomor (1 -> 2 -> 3), sedangkan A*
     memilih makanan terdekat berikutnya sejak awal berdasarkan heuristik Manhattan
     (misal 3 -> 1 -> 2) dengan perlindungan anti-buntu hingga semua makanan habis.
   - Setelah kedua algoritma selesai dijalankan pada peta yang sama, tombol "HASIL"
     aktif untuk membuka tabel perbandingan.
4. Layar 4 - Hasil Perbandingan: Tabel gabungan BFS vs A* + tombol "LIHAT 2 LAYAR" & "MAIN LAGI".
5. Layar 5 - Replay 2 Layar (BFS vs A*): Memutar ulang & membandingkan visual jalur
   BFS dan A* secara berdampingan pada peta yang sama.
"""

import sys
import pygame

from src.ai.astar import find_path as astar_find_path, manhattan_distance
from src.ai.bfs import find_path as bfs_find_path
from src.game.board import Board
from src.game.food import Food
from src.game.snake import Snake
from src.utils.metrics import record_search_metrics

pygame.init()

WIDTH = 1220
HEIGHT = 740
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game | BFS vs A* Pathfinder")

clock = pygame.time.Clock()

# Palet warna WARM CREAM - SAGE - FOREST GREEN - CORAL
# Bagian ini hanya mengatur warna; logika BFS/A* tetap dipertahankan.
BACKGROUND = (244, 239, 231)       # Latar utama cream lembut
BOARD_COLOR = (251, 248, 240)      # Latar papan permainan
PANEL_COLOR = (250, 248, 240)      # Panel statistik dan kartu
NAVY_MID = (207, 221, 207)         # Header tabel sage muda
STEPPER_BG = (231, 235, 222)       # Kotak angka pengaturan
GRID_COLOR = (202, 204, 190)       # Garis grid dan border
SNAKE_DARK = (40, 91, 65)          # Kepala ular hijau tua
SNAKE_COLOR = (67, 126, 88)        # Tubuh ular
SNAKE_LIGHT = (160, 193, 160)      # Aksen ular
FOOD_COLOR = (215, 122, 80)        # Makanan aktif coral
FOOD_QUEUE_COLOR = (231, 166, 125) # Makanan berikutnya
OBSTACLE_COLOR = (164, 171, 158)   # Rintangan abu sage
TEXT_COLOR = (39, 58, 46)          # Teks utama hijau gelap
MUTED = (103, 119, 104)            # Teks sekunder
BUTTON_COLOR = (75, 125, 91)       # Tombol hijau sage
BUTTON_HOVER = (93, 145, 108)      # Tombol saat diarahkan mouse
ACCENT_ORANGE = (211, 119, 79)     # Aksen coral untuk BFS
PURPLE = (48, 91, 65)              # Hijau forest untuk A* dan tombol aksi
CYAN = (100, 145, 111)             # Aksen sage untuk tombol utama
WHITE = (255, 253, 247)            # Putih hangat untuk teks di tombol
DISABLED_COLOR = (190, 199, 184)   # Tombol nonaktif
PATH_BFS_COLOR = (218, 126, 86)    # Jejak BFS coral
PATH_ASTAR_COLOR = (113, 158, 173) # Jejak A* dusty blue

# Font
hero_font = pygame.font.SysFont("Arial", 54, bold=True)
title_font = pygame.font.SysFont("Arial", 40, bold=True)
heading_font = pygame.font.SysFont("Arial", 24, bold=True)
subhead_font = pygame.font.SysFont("Arial", 17, bold=True)
button_font = pygame.font.SysFont("Arial", 18, bold=True)
small_btn_font = pygame.font.SysFont("Arial", 14, bold=True)
body_font = pygame.font.SysFont("Arial", 16)
small_font = pygame.font.SysFont("Arial", 13)
mono_font = pygame.font.SysFont("Consolas", 13)
tree_node_font = pygame.font.SysFont("Consolas", 10, bold=True)

# Grid permainan
ROWS = 20
COLS = 20
START_SNAKE = [(10, 4), (10, 3), (10, 2)]

# State utama: MENU -> CONFIG -> PLAYING -> RESULTS -> REPLAY_DUAL
state = "MENU"
running = True

first_algo = "BFS"          # Algoritma pertama yang dipilih di Layar 2 ("BFS" | "A*")
current_algo = "BFS"        # Algoritma yang sedang aktif di Layar 3
placement_mode = "FOOD"     # "FOOD" | "WALL" | "ERASE"

food_count = 3
obstacle_count = 1

board = Board(ROWS, COLS)
food_mgr = Food()
snake = Snake(START_SNAKE)

# Menyimpan urutan asli makanan yang ditaruh pemain agar reset / ganti algoritma tetap identik
original_food_order = []

paused = True
round_done = False
move_timer = 0
MOVE_DELAY = 150
trial_counter = 0

active_run = {
    "path": [],
    "step_idx": 0,
    "food_idx": 0,
    "time_ms": 0.0,
    "nodes": 0,
    "search_traces": [],
    "steps": 0,
    "finished": False,
    "success": False,
    "trail": [START_SNAKE[0]],
    "ordered_foods": [],
}

# Menyimpan hasil pada peta saat ini untuk perbandingan langsung BFS vs A*
map_results = {"BFS": None, "A*": None}
# Menyimpan data replay tiap algoritma untuk tampilan 2 layar setelah hasil
algo_replays = {"BFS": None, "A*": None}

# State untuk Layar 5 - Replay 2 Layar (BFS vs A*)
replay_paused = False
replay_timer = 0
replay_step = 0
replay_max_steps = 0
replay_node_step = 0
replay_max_nodes = 0

tracking_history = []
status_message = ""

# ------------------------------------------------------------
# Koordinat Tombol & Panel
# ------------------------------------------------------------

# Layar 1 - Menu Start
start_button = pygame.Rect(WIDTH // 2 - 165, 425, 330, 68)

# Layar 2 - Pilih Algoritma + Pengaturan
bfs_choice_btn = pygame.Rect(WIDTH // 2 - 260, 215, 240, 76)
astar_choice_btn = pygame.Rect(WIDTH // 2 + 20, 215, 240, 76)

food_minus_btn = pygame.Rect(WIDTH // 2 + 25, 330, 46, 44)
food_plus_btn = pygame.Rect(WIDTH // 2 + 175, 330, 46, 44)
obs_minus_btn = pygame.Rect(WIDTH // 2 + 25, 395, 46, 44)
obs_plus_btn = pygame.Rect(WIDTH // 2 + 175, 395, 46, 44)

next_button = pygame.Rect(WIDTH // 2 - 260, 480, 520, 64)
config_back_btn = pygame.Rect(60, 650, 140, 42)

# Layar 3 - Papan Permainan
LEFT_PANEL = pygame.Rect(34, 82, 260, 496)
BOARD_X = 345
BOARD_Y = 82
CELL_SIZE = 25

RIGHT_X = 945
RIGHT_W = 240

taro_makan_btn = pygame.Rect(RIGHT_X, 90, RIGHT_W, 52)
taro_dinding_btn = pygame.Rect(RIGHT_X, 154, RIGHT_W, 52)
hapus_sel_btn = pygame.Rect(RIGHT_X, 218, RIGHT_W, 44)

stop_button = pygame.Rect(RIGHT_X, 286, RIGHT_W, 58)
go_button = pygame.Rect(RIGHT_X, 356, RIGHT_W, 58)

next_algo_btn = pygame.Rect(RIGHT_X, 434, RIGHT_W, 48)
reset_round_btn = pygame.Rect(RIGHT_X, 496, 114, 44)
hasil_table_btn = pygame.Rect(RIGHT_X + 126, 496, 114, 44)
game_back_btn = pygame.Rect(56, 510, 210, 44)  # Tombol kembali di panel kiri

# Layar 4 - Hasil Perbandingan
view_dual_results_btn = pygame.Rect(WIDTH // 2 - 330, 585, 310, 58)
again_button = pygame.Rect(WIDTH // 2 + 20, 585, 250, 58)
results_back_btn = pygame.Rect(34, 650, 150, 44)

# Layar 5 - Replay 2 Layar (BFS vs A*)
replay_toggle_btn = pygame.Rect(WIDTH // 2 - 355, 645, 220, 48)
replay_restart_btn = pygame.Rect(WIDTH // 2 - 110, 645, 220, 48)
replay_back_btn = pygame.Rect(WIDTH // 2 + 135, 645, 220, 48)


# ------------------------------------------------------------
# Helper Gambar
# ------------------------------------------------------------

def draw_text(text, font, color, center):
    img = font.render(str(text), True, color)
    rect = img.get_rect(center=center)
    screen.blit(img, rect)


def draw_left_text(text, font, color, pos):
    img = font.render(str(text), True, color)
    screen.blit(img, pos)


def draw_button(text, rect, enabled=True, selected=False, custom_bg=None, custom_fg=WHITE, font_obj=button_font):
    mouse_pos = pygame.mouse.get_pos()
    if not enabled:
        bg = DISABLED_COLOR
    elif custom_bg is not None:
        bg = custom_bg
    elif selected:
        bg = ACCENT_ORANGE
    elif rect.collidepoint(mouse_pos):
        bg = BUTTON_HOVER
    else:
        bg = BUTTON_COLOR

    pygame.draw.rect(screen, (214, 207, 194), rect.move(0, 3), border_radius=14)
    pygame.draw.rect(screen, bg, rect, border_radius=14)
    pygame.draw.rect(screen, GRID_COLOR, rect, width=1, border_radius=14)
    draw_text(text, font_obj, custom_fg, rect.center)


def draw_panel(rect, bg=PANEL_COLOR, radius=14):
    pygame.draw.rect(screen, (214, 207, 194), rect.move(0, 4), border_radius=radius)
    pygame.draw.rect(screen, bg, rect, border_radius=radius)
    pygame.draw.rect(screen, GRID_COLOR, rect, width=1, border_radius=radius)


def draw_pixel_snake_logo(center_x, top_y):
    """Menggambar ilustrasi ular pixel pada layar utama."""
    px = 9
    blocks = [
        (0, 2, SNAKE_DARK), (0, 3, SNAKE_COLOR),
        (1, 3, SNAKE_LIGHT), (2, 3, SNAKE_COLOR), (3, 3, SNAKE_DARK),
        (3, 2, SNAKE_LIGHT), (4, 2, SNAKE_COLOR), (5, 2, SNAKE_LIGHT),
        (6, 2, SNAKE_COLOR), (6, 3, SNAKE_DARK), (7, 3, SNAKE_COLOR),
        (8, 3, SNAKE_LIGHT), (8, 2, SNAKE_COLOR), (8, 1, SNAKE_DARK),
        (9, 0, SNAKE_COLOR), (10, 0, SNAKE_COLOR), (11, 0, SNAKE_DARK),
        (9, 1, SNAKE_LIGHT), (10, 1, SNAKE_COLOR), (11, 1, SNAKE_COLOR),
        (9, 2, SNAKE_DARK), (10, 2, SNAKE_DARK),
    ]
    start_x = center_x - (13 * px) // 2
    for col, row, color in blocks:
        pygame.draw.rect(
            screen,
            color,
            (start_x + col * px, top_y + row * px, px, px),
        )
    pygame.draw.rect(screen, (38, 58, 44), (start_x + 10 * px + 2, top_y + 2, 4, 4))
    pygame.draw.rect(screen, ACCENT_ORANGE, (start_x + 12 * px, top_y + px + 2, px, 3))
    pygame.draw.rect(screen, ACCENT_ORANGE, (start_x + 13 * px, top_y + px - 1, 4, 3))
    pygame.draw.rect(screen, ACCENT_ORANGE, (start_x + 13 * px, top_y + px + 5, 4, 3))


# ------------------------------------------------------------
# Logika Simulasi Bergantian & Pencarian Aman Anti-Buntu
# ------------------------------------------------------------

def reset_active_run():
    active_run["path"] = []
    active_run["step_idx"] = 0
    active_run["food_idx"] = 0
    active_run["time_ms"] = 0.0
    active_run["nodes"] = 0
    active_run["search_traces"] = []
    active_run["steps"] = 0
    active_run["finished"] = False
    active_run["success"] = False
    active_run["trail"] = [START_SNAKE[0]]
    active_run["ordered_foods"] = list(food_mgr.items)


def _run_search(algo_name, start, goal, blocked):
    if algo_name == "BFS":
        res = bfs_find_path(start, goal, blocked, (ROWS, COLS))
        return (
            res.get("path") or [],
            res.get("elapsed_time", 0.0),
            res.get("explored_nodes", 0),
            res.get("success", False),
            res.get("explored_order", []),
            res.get("explored_edges", []),
        )
    path, met = astar_find_path(start, goal, blocked, (ROWS, COLS))
    return (
        path or [],
        met.get("elapsed_time", 0.0),
        met.get("explored_nodes", 0),
        met.get("success", False),
        met.get("explored_order", []),
        met.get("explored_edges", []),
    )


def _simulate_body_after_path(current_segments, path):
    """Memprediksi posisi tubuh ular setelah memakan makanan di ujung `path`."""
    segs = list(current_segments)
    for idx in range(1, len(path)):
        segs.insert(0, path[idx])
        if idx < len(path) - 1:
            segs.pop()
    return segs


def compute_segment():
    """
    - BFS: Mengambil makanan sesuai urutan nomor (1 -> 2 -> 3), namun menunda target
      jika masuk ke kantong buntu yang mengurung ular.
    - A* : Selalu memilih makanan terdekat berikutnya sejak langkah pertama berdasarkan
      heuristik Manhattan distance terkecil (misal 3 -> 1 -> 2) dengan jalur keluar aman.
    """
    if active_run["food_idx"] >= len(food_mgr.items):
        active_run["path"] = []
        active_run["step_idx"] = 0
        active_run["finished"] = True
        active_run["success"] = True
        return True

    blocked_now = set(board.obstacles) | set(snake.segments[1:-1])
    remaining_indices = list(range(active_run["food_idx"], len(food_mgr.items)))

    if current_algo == "A*":
        remaining_indices.sort(
            key=lambda idx: manhattan_distance(snake.head, food_mgr.items[idx])
        )

    chosen_idx = None
    chosen_result = None

    for idx in remaining_indices:
        candidate_goal = food_mgr.items[idx]
        path, t_ms, nodes, ok, explored_order, explored_edges = _run_search(
            current_algo, snake.head, candidate_goal, blocked_now
        )
        if not ok:
            continue

        others = [food_mgr.items[j] for j in remaining_indices if j != idx]
        if others:
            future_segs = _simulate_body_after_path(snake.segments, path)
            future_blocked = set(board.obstacles) | set(future_segs[1:-1])
            has_escape = any(
                _run_search("A*", future_segs[0], nxt_goal, future_blocked)[3]
                for nxt_goal in others
            )
            if not has_escape:
                if chosen_result is None:
                    chosen_idx = idx
                    chosen_result = (path, t_ms, nodes, ok, explored_order, explored_edges)
                continue

        chosen_idx = idx
        chosen_result = (path, t_ms, nodes, ok, explored_order, explored_edges)
        break

    if chosen_result is None:
        active_run["path"] = []
        active_run["step_idx"] = 0
        active_run["finished"] = True
        active_run["success"] = False
        return False

    if chosen_idx != active_run["food_idx"]:
        cur = active_run["food_idx"]
        food_mgr.items[cur], food_mgr.items[chosen_idx] = (
            food_mgr.items[chosen_idx],
            food_mgr.items[cur],
        )

    active_run["ordered_foods"] = list(food_mgr.items)
    path, t_ms, nodes, ok, explored_order, explored_edges = chosen_result
    active_run["path"] = path
    active_run["step_idx"] = 0
    active_run["time_ms"] += t_ms
    active_run["search_traces"].append(
        {
            "offset": active_run["nodes"],
            "explored_order": list(explored_order),
            "explored_edges": list(explored_edges),
        }
    )
    active_run["nodes"] += nodes
    active_run["success"] = ok
    return ok


def initialize_empty_arena():
    """Memulai papan bersih (hanya ular) agar pemain menaruh sendiri makanan & dinding."""
    global current_algo, placement_mode, original_food_order
    current_algo = first_algo
    placement_mode = "FOOD"
    board.clear()
    food_mgr.clear()
    original_food_order = []
    map_results["BFS"] = None
    map_results["A*"] = None
    algo_replays["BFS"] = None
    algo_replays["A*"] = None
    prepare_round_paths(auto_start=False)


def prepare_round_paths(auto_start=False):
    """Menyiapkan ulang posisi ular di titik awal untuk menjalankan `current_algo`."""
    global paused, round_done, move_timer, status_message

    snake.reset()
    if original_food_order:
        food_mgr.set_foods(list(original_food_order))
    else:
        food_mgr.reset_progress()

    paused = not auto_start
    round_done = False
    move_timer = 0
    reset_active_run()

    if not food_mgr.items:
        status_message = (
            f"Papan kosong: klik 'Taro Makan' (0/{food_count}) & 'Taro Dinding' (0/{obstacle_count}) di grid."
        )
        return

    ok = compute_segment()
    if not ok:
        round_done = True
        status_message = "Jalur tertutup dinding! Hapus/geser dinding agar semua makanan bisa dijangkau."
    elif auto_start:
        status_message = f"[{current_algo}] Berjalan menghabiskan semua {len(food_mgr.items)} makanan..."
    else:
        status_message = (
            f"Giliran {current_algo} | Makanan ({len(food_mgr.items)}/{food_count}) | "
            f"Dinding ({len(board.obstacles)}/{obstacle_count}). Klik GO untuk mulai."
        )


def complete_algo_run_and_record():
    """Dipanggil saat `current_algo` selesai menghabiskan semua makanan."""
    global round_done, paused, trial_counter, status_message

    if round_done:
        return
    round_done = True
    paused = True
    trial_counter += 1

    map_results[current_algo] = {
        "time": active_run["time_ms"],
        "cost": active_run["steps"],
        "nodes": active_run["nodes"],
        "path_length": active_run["steps"],
        "success": active_run["success"],
    }

    algo_replays[current_algo] = {
        "trail": list(active_run["trail"]),
        "foods": list(active_run["ordered_foods"]),
        "time_ms": active_run["time_ms"],
        "cost": active_run["steps"],
        "nodes": active_run["nodes"],
        "path_length": active_run["steps"],
        "search_traces": [
            {
                "offset": trace["offset"],
                "explored_order": list(trace["explored_order"]),
                "explored_edges": list(trace["explored_edges"]),
            }
            for trace in active_run["search_traces"]
        ],
    }

    record_search_metrics(
        active_run["time_ms"],
        active_run["nodes"],
        active_run["steps"],
        active_run["success"],
        algorithm=current_algo,
        scenario=f"{len(food_mgr.items)}mkn-{len(board.obstacles)}obs",
        percobaan=trial_counter,
    )

    tracking_history.insert(
        0,
        {
            "no": trial_counter,
            "algorithm": current_algo,
            "food_order": " -> ".join(
                str(original_food_order.index(food) + 1)
                for food in active_run["ordered_foods"]
                if food in original_food_order
            ) or "-",
            "time": active_run["time_ms"] / 1000.0,
            "cost": active_run["steps"],
            "nodes": active_run["nodes"],
            "path_length": active_run["steps"],
        },
    )

    other_algo = "A*" if current_algo == "BFS" else "BFS"
    if map_results[other_algo] is None:
        status_message = (
            f"{current_algo} Selesai! Klik 'Lanjut {other_algo}' untuk menguji {other_algo} di peta yang sama."
        )
    else:
        status_message = "BFS & A* selesai pada peta yang sama! Klik 'HASIL' untuk tabel perbandingan."


def step_simulation():
    if paused or round_done or not food_mgr.items or active_run["finished"]:
        return

    path = active_run["path"]
    goal = food_mgr.items[active_run["food_idx"]]

    if active_run["step_idx"] + 1 < len(path):
        active_run["step_idx"] += 1
        next_pos = path[active_run["step_idx"]]
        will_eat = next_pos == goal
        moved = snake.move_to(next_pos, board, eat=will_eat)
        if not moved:
            active_run["finished"] = True
            active_run["success"] = False
            complete_algo_run_and_record()
            return
        active_run["steps"] += 1
        active_run["trail"].append(next_pos)

        if will_eat:
            active_run["food_idx"] += 1
            if active_run["food_idx"] >= len(food_mgr.items):
                active_run["finished"] = True
                active_run["success"] = True
                complete_algo_run_and_record()
            else:
                if not compute_segment():
                    complete_algo_run_and_record()
    else:
        active_run["finished"] = True
        complete_algo_run_and_record()


# ------------------------------------------------------------
# Layar 1 - Menu Start
# ------------------------------------------------------------

def draw_menu():
    screen.fill(BACKGROUND)

    snake_surf = hero_font.render("SNAKE ", True, SNAKE_DARK)
    game_surf = hero_font.render("GAME", True, ACCENT_ORANGE)
    total_w = snake_surf.get_width() + game_surf.get_width()
    start_x = WIDTH // 2 - total_w // 2
    screen.blit(snake_surf, (start_x, 220))
    screen.blit(game_surf, (start_x + snake_surf.get_width(), 220))

    draw_pixel_snake_logo(WIDTH // 2, 315)

    draw_button("START", start_button)
    draw_text("Pilih algoritma untuk memulai", body_font, MUTED, (WIDTH // 2, 520))


# ------------------------------------------------------------
# Layar 2 - Pilih Algoritma + Pengaturan
# ------------------------------------------------------------

def draw_config():
    screen.fill(BACKGROUND)
    draw_panel(pygame.Rect(180, 65, WIDTH - 360, 600), BOARD_COLOR, radius=20)

    draw_text("PILIH ALGORITMA", title_font, SNAKE_DARK, (WIDTH // 2, 145))

    draw_button("BFS", bfs_choice_btn, selected=(first_algo == "BFS"), custom_bg=ACCENT_ORANGE)
    draw_button("A*", astar_choice_btn, selected=(first_algo == "A*"), custom_bg=PURPLE)

    # Stepper Jumlah Makanan
    draw_left_text("Jumlah Makanan", heading_font, TEXT_COLOR, (WIDTH // 2 - 255, 338))
    draw_button("-", food_minus_btn)
    pygame.draw.rect(screen, STEPPER_BG, (WIDTH // 2 + 83, 330, 80, 44), border_radius=10)
    draw_text(food_count, button_font, TEXT_COLOR, (WIDTH // 2 + 123, 352))
    draw_button("+", food_plus_btn)

    # Stepper Jumlah Rintangan
    draw_left_text("Jumlah Rintangan", heading_font, TEXT_COLOR, (WIDTH // 2 - 255, 403))
    draw_button("-", obs_minus_btn)
    pygame.draw.rect(screen, STEPPER_BG, (WIDTH // 2 + 83, 395, 80, 44), border_radius=10)
    draw_text(obstacle_count, button_font, TEXT_COLOR, (WIDTH // 2 + 123, 417))
    draw_button("+", obs_plus_btn)

    draw_button("NEXT", next_button)
    draw_button("KEMBALI", config_back_btn, font_obj=small_btn_font)


# ------------------------------------------------------------
# Layar 3 - Papan Permainan
# ------------------------------------------------------------

def draw_board():
    board_w = COLS * CELL_SIZE
    board_h = ROWS * CELL_SIZE

    pygame.draw.rect(screen, BOARD_COLOR, (BOARD_X, BOARD_Y, board_w, board_h))

    path_list = active_run["path"]
    path_color = PATH_BFS_COLOR if current_algo == "BFS" else PATH_ASTAR_COLOR
    if path_list:
        limit = min(len(path_list), active_run["step_idx"] + 1)
        for r, c in path_list[:limit]:
            pygame.draw.rect(
                screen,
                path_color,
                (BOARD_X + c * CELL_SIZE + 3, BOARD_Y + r * CELL_SIZE + 3, CELL_SIZE - 6, CELL_SIZE - 6),
                border_radius=4,
            )

    for r, c in board.obstacles:
        pygame.draw.rect(
            screen,
            OBSTACLE_COLOR,
            (BOARD_X + c * CELL_SIZE + 2, BOARD_Y + r * CELL_SIZE + 2, CELL_SIZE - 4, CELL_SIZE - 4),
            border_radius=4,
        )

    active_food_idx = active_run["food_idx"]
    for idx in range(active_food_idx, len(food_mgr.items)):
        fr, fc = food_mgr.items[idx]
        center = (BOARD_X + fc * CELL_SIZE + CELL_SIZE // 2, BOARD_Y + fr * CELL_SIZE + CELL_SIZE // 2)
        radius = CELL_SIZE // 2 - 3
        is_active = idx == active_food_idx
        display_num = (
            original_food_order.index((fr, fc)) + 1
            if (fr, fc) in original_food_order
            else idx + 1
        )

        pygame.draw.circle(
            screen,
            FOOD_COLOR if is_active else FOOD_QUEUE_COLOR,
            center,
            radius,
        )
        pygame.draw.circle(screen, FOOD_COLOR, center, radius, 2)
        if len(food_mgr.items) > 1:
            draw_text(
                str(display_num),
                small_font,
                WHITE if is_active else TEXT_COLOR,
                center,
            )

    for idx, (sr, sc) in enumerate(snake.segments):
        pygame.draw.rect(
            screen,
            SNAKE_COLOR,
            (BOARD_X + sc * CELL_SIZE + 2, BOARD_Y + sr * CELL_SIZE + 2, CELL_SIZE - 4, CELL_SIZE - 4),
            border_radius=5,
        )
        if idx == 0:
            eye_y = BOARD_Y + sr * CELL_SIZE + CELL_SIZE // 2
            pygame.draw.circle(screen, (38, 58, 44), (BOARD_X + sc * CELL_SIZE + 6, eye_y), 2)
            pygame.draw.circle(screen, (38, 58, 44), (BOARD_X + sc * CELL_SIZE + CELL_SIZE - 6, eye_y), 2)

    for r in range(ROWS + 1):
        y = BOARD_Y + r * CELL_SIZE
        pygame.draw.line(screen, GRID_COLOR, (BOARD_X, y), (BOARD_X + board_w, y), 1)
    for c in range(COLS + 1):
        x = BOARD_X + c * CELL_SIZE
        pygame.draw.line(screen, GRID_COLOR, (x, BOARD_Y), (x, BOARD_Y + board_h), 1)


def draw_game():
    screen.fill(BACKGROUND)

    draw_left_text(status_message, small_font, TEXT_COLOR, (34, 18))

    draw_panel(LEFT_PANEL)
    cur_idx = active_run["food_idx"]
    goal = food_mgr.items[cur_idx] if cur_idx < len(food_mgr.items) else None
    g_val = active_run["steps"]
    h_val = manhattan_distance(snake.head, goal) if goal else 0
    f_val = g_val + h_val

    draw_left_text(current_algo, title_font, ACCENT_ORANGE if current_algo == "BFS" else PURPLE, (56, 108))
    draw_left_text(f"Waktu: {active_run['time_ms'] / 1000.0:.4f} s", body_font, TEXT_COLOR, (56, 172))
    draw_left_text(f"Cost Value: {f_val}", body_font, TEXT_COLOR, (56, 214))
    draw_left_text(f"Node: {active_run['nodes']}", body_font, TEXT_COLOR, (56, 256))
    draw_left_text(f"g(n)={g_val} | h(n)={h_val}", small_font, MUTED, (56, 290))
    draw_left_text(
        f"Makanan: {min(cur_idx, len(food_mgr.items))}/{len(food_mgr.items)} | Dinding: {len(board.obstacles)}/{obstacle_count}",
        small_font,
        MUTED,
        (56, 314),
    )

    if round_done and active_run["success"]:
        badge_rect = pygame.Rect(56, 360, 210, 52)
        pygame.draw.rect(screen, ACCENT_ORANGE, badge_rect, border_radius=12)
        draw_text("Selesai", button_font, WHITE, badge_rect.center)
    else:
        status_badge = "SIAP / STOP" if paused else "BERJALAN"
        badge_rect = pygame.Rect(56, 360, 210, 52)
        pygame.draw.rect(screen, BUTTON_COLOR, badge_rect, border_radius=12)
        draw_text(status_badge, button_font, WHITE, badge_rect.center)

    bfs_stat = "Selesai" if map_results["BFS"] is not None else "Belum"
    astar_stat = "Selesai" if map_results["A*"] is not None else "Belum"
    draw_left_text(f"Status BFS : {bfs_stat}", small_font, TEXT_COLOR, (56, 442))
    draw_left_text(f"Status A*   : {astar_stat}", small_font, TEXT_COLOR, (56, 466))
    draw_button("KEMBALI", game_back_btn, font_obj=small_btn_font)

    draw_board()

    can_edit = map_results["BFS"] is None and map_results["A*"] is None
    draw_button(
        f"Taro Makan ({len(food_mgr.items)}/{food_count})",
        taro_makan_btn,
        enabled=can_edit,
        selected=(placement_mode == "FOOD" and can_edit),
        custom_bg=(ACCENT_ORANGE if placement_mode == "FOOD" else NAVY_MID) if can_edit else DISABLED_COLOR,
        custom_fg=WHITE if (placement_mode == "FOOD" or not can_edit) else TEXT_COLOR,
        font_obj=small_btn_font,
    )
    draw_button(
        f"Taro Dinding ({len(board.obstacles)}/{obstacle_count})",
        taro_dinding_btn,
        enabled=can_edit,
        selected=(placement_mode == "WALL" and can_edit),
        custom_bg=(ACCENT_ORANGE if placement_mode == "WALL" else NAVY_MID) if can_edit else DISABLED_COLOR,
        custom_fg=WHITE if (placement_mode == "WALL" or not can_edit) else TEXT_COLOR,
        font_obj=small_btn_font,
    )
    draw_button(
        "Hapus Sel",
        hapus_sel_btn,
        enabled=can_edit,
        selected=(placement_mode == "ERASE" and can_edit),
        custom_bg=(ACCENT_ORANGE if placement_mode == "ERASE" else NAVY_MID) if can_edit else DISABLED_COLOR,
        custom_fg=WHITE if (placement_mode == "ERASE" or not can_edit) else TEXT_COLOR,
        font_obj=small_btn_font,
    )

    draw_button("STOP", stop_button, custom_bg=ACCENT_ORANGE)
    draw_button("GO", go_button, enabled=(len(food_mgr.items) > 0 and not round_done), custom_bg=PURPLE)

    other_algo = "A*" if current_algo == "BFS" else "BFS"
    can_switch_next = round_done and map_results[other_algo] is None
    draw_button(
        f"Lanjut {other_algo}",
        next_algo_btn,
        enabled=can_switch_next,
        custom_bg=PURPLE if can_switch_next else DISABLED_COLOR,
        font_obj=small_btn_font,
    )

    both_done = map_results["BFS"] is not None and map_results["A*"] is not None
    draw_button("RESET", reset_round_btn, font_obj=small_btn_font)
    draw_button(
        "HASIL",
        hasil_table_btn,
        enabled=both_done,
        custom_bg=CYAN if both_done else DISABLED_COLOR,
        font_obj=small_btn_font,
    )

    # Tabel riwayat pengujian dengan kolom yang jelas.
    hist_rect = pygame.Rect(34, 608, WIDTH - 68, 112)
    draw_panel(hist_rect)
    draw_left_text(
        "HISTORY / HASIL TRACKING (Tersimpan otomatis ke CSV)",
        subhead_font,
        CYAN,
        (50, 613),
    )

    columns = [
        ("No.", 50, 55),
        ("Algoritma", 108, 105),
        ("Urutan Makanan", 218, 190),
        ("Waktu (s)", 415, 135),
        ("Cost Value", 555, 130),
        ("Node", 690, 110),
        ("Panjang Jalur", 805, 160),
    ]
    header_y = 638
    row_y = 659
    row_h = 17

    for label, x, width in columns:
        pygame.draw.rect(
            screen, NAVY_MID, pygame.Rect(x - 3, header_y, width, 19),
            border_radius=3
        )
        draw_left_text(label, small_btn_font, WHITE, (x, header_y + 2))

    for idx, item in enumerate(tracking_history[:3]):
        y = row_y + idx * row_h
        if idx % 2 == 0:
            pygame.draw.rect(
                screen, (237, 239, 228),
                pygame.Rect(47, y - 1, WIDTH - 94, row_h),
                border_radius=2
            )

        if isinstance(item, dict):
            values = [
                str(item.get("no", idx + 1)),
                str(item.get("algorithm", "-")),
                str(item.get("food_order", "-")),
                f"{item.get('time', 0):.4f}",
                str(item.get("cost", 0)),
                str(item.get("nodes", 0)),
                str(item.get("path_length", 0)),
            ]
        else:
            values = [str(idx + 1), "-", str(item)[:24], "-", "-", "-", "-"]

        for value, (_, x, _) in zip(values, columns):
            draw_left_text(value, small_font, TEXT_COLOR, (x, y))


# Layar 4 - Hasil Perbandingan
# ------------------------------------------------------------

def draw_results():
    screen.fill(BACKGROUND)
    draw_text("HASIL PERBANDINGAN", title_font, SNAKE_DARK, (WIDTH // 2, 110))

    table_x = WIDTH // 2 - 330
    table_y = 185
    col_w = 220
    row_h = 68

    headers = ["", "BFS", "A*"]
    for col, title in enumerate(headers):
        rect = pygame.Rect(table_x + col * col_w, table_y, col_w, 60)
        bg = BUTTON_COLOR if col > 0 else BOARD_COLOR
        pygame.draw.rect(screen, bg, rect)
        pygame.draw.rect(screen, GRID_COLOR, rect, 1)
        if title:
            draw_text(title, heading_font, WHITE, rect.center)

    rows_spec = [
        ("Waktu", "time", lambda v: f"{v / 1000.0:.4f} s"),
        ("Cost Value", "cost", lambda v: str(v)),
        ("Node", "nodes", lambda v: str(v)),
        ("Panjang Jalur", "path_length", lambda v: str(v)),
    ]

    b_res = map_results.get("BFS")
    a_res = map_results.get("A*")

    for r_idx, (label, key, fmt) in enumerate(rows_spec):
        y = table_y + 60 + r_idx * row_h

        l_rect = pygame.Rect(table_x, y, col_w, row_h)
        pygame.draw.rect(screen, BOARD_COLOR, l_rect)
        pygame.draw.rect(screen, GRID_COLOR, l_rect, 1)
        draw_left_text(label, button_font, TEXT_COLOR, (table_x + 24, y + 22))

        b_val = b_res.get(key) if b_res else None
        a_val = a_res.get(key) if a_res else None
        winner = None
        if b_val is not None and a_val is not None:
            if b_val < a_val:
                winner = "BFS"
            elif a_val < b_val:
                winner = "A*"
            else:
                winner = "A*"

        for c_idx, (alg, res) in enumerate([("BFS", b_res), ("A*", a_res)], start=1):
            rect = pygame.Rect(table_x + c_idx * col_w, y, col_w, row_h)
            is_win = winner == alg
            pygame.draw.rect(screen, ACCENT_ORANGE if is_win else BOARD_COLOR, rect)
            pygame.draw.rect(screen, GRID_COLOR, rect, 1)
            txt = "—" if res is None else fmt(res.get(key, 0))
            draw_text(txt, button_font, WHITE if is_win else TEXT_COLOR, rect.center)

    can_replay = algo_replays["BFS"] is not None and algo_replays["A*"] is not None
    draw_button(
        "LIHAT 2 LAYAR",
        view_dual_results_btn,
        enabled=can_replay,
        custom_bg=CYAN if can_replay else DISABLED_COLOR,
    )
    draw_button("MAIN LAGI", again_button)
    draw_button("KEMBALI", results_back_btn, font_obj=small_btn_font)


# ------------------------------------------------------------
# Layar 5 - Replay 2 Layar (BFS vs A* Berdampingan)
# ------------------------------------------------------------

def start_dual_replay():
    global state, replay_paused, replay_timer, replay_step, replay_max_steps
    global replay_node_step, replay_max_nodes
    b_trail = algo_replays["BFS"]["trail"] if algo_replays["BFS"] else [START_SNAKE[0]]
    a_trail = algo_replays["A*"]["trail"] if algo_replays["A*"] else [START_SNAKE[0]]
    replay_max_steps = max(len(b_trail) - 1, len(a_trail) - 1, 0)
    replay_max_nodes = max(
        (rep.get("nodes", 0) for rep in algo_replays.values() if rep),
        default=0,
    )
    replay_step = 0
    replay_node_step = 0
    replay_timer = 0
    replay_paused = False
    state = "REPLAY_DUAL"


def _draw_single_replay_board(bx, by, cell_sz, algo_name, trail, foods, path_color):
    board_w = COLS * cell_sz
    board_h = ROWS * cell_sz

    rep = algo_replays[algo_name]
    step_here = min(replay_step, max(0, len(trail) - 1))
    current_pos = trail[step_here] if trail else START_SNAKE[0]
    visible_node_count = min(replay_node_step, rep["nodes"])

    draw_left_text(
        f"{algo_name}  |  Langkah: {step_here}/{max(0, len(trail) - 1)}  |  Node: {visible_node_count}/{rep['nodes']}  |  {rep['time_ms'] / 1000.0:.4f}s",
        small_font,
        SNAKE_DARK,
        (bx, by - 24),
    )

    pygame.draw.rect(screen, BOARD_COLOR, (bx, by, board_w, board_h))

    # Jejak langkah yang sudah dilewati pada replay ini
    for r, c in trail[: step_here + 1]:
        pygame.draw.rect(
            screen,
            path_color,
            (bx + c * cell_sz + 2, by + r * cell_sz + 2, cell_sz - 4, cell_sz - 4),
            border_radius=3,
        )

    # Dinding / rintangan pada peta
    for r, c in board.obstacles:
        pygame.draw.rect(
            screen,
            OBSTACLE_COLOR,
            (bx + c * cell_sz + 2, by + r * cell_sz + 2, cell_sz - 4, cell_sz - 4),
            border_radius=3,
        )

    # Makanan beserta nomor urut yang dipilih algoritma tersebut
    eaten_set = set(trail[: step_here + 1])
    for idx, (fr, fc) in enumerate(foods):
        if (fr, fc) in eaten_set:
            continue
        center = (bx + fc * cell_sz + cell_sz // 2, by + fr * cell_sz + cell_sz // 2)
        radius = max(5, cell_sz // 2 - 2)
        pygame.draw.circle(screen, FOOD_COLOR, center, radius)
        pygame.draw.circle(screen, WHITE, center, radius, 1)
        if len(foods) > 1:
            draw_text(str(idx + 1), small_font, WHITE, center)

    # Susunan segmen ular sesuai jejak langkah saat ini
    segs = []
    for k in range(len(START_SNAKE)):
        idx_pos = max(0, step_here - k)
        if idx_pos < len(trail):
            segs.append(trail[idx_pos])

    for idx, (sr, sc) in enumerate(segs):
        pygame.draw.rect(
            screen,
            SNAKE_DARK if idx == 0 else SNAKE_COLOR,
            (bx + sc * cell_sz + 2, by + sr * cell_sz + 2, cell_sz - 4, cell_sz - 4),
            border_radius=4,
        )

    pygame.draw.rect(screen, GRID_COLOR, (bx, by, board_w, board_h), 1)
    for r in range(1, ROWS):
        y = by + r * cell_sz
        pygame.draw.line(screen, GRID_COLOR, (bx, y), (bx + board_w, y), 1)
    for c in range(1, COLS):
        x = bx + c * cell_sz
        pygame.draw.line(screen, GRID_COLOR, (x, by), (x, by + board_h), 1)

    # Jejak pencarian tumbuh dari node awal. Garis mempertahankan posisi
    # sel sebenarnya agar cabang tetap sesuai dengan peta dan rintangan.
    for trace in rep.get("search_traces", []):
        trace_limit = max(
            0,
            min(len(trace["explored_order"]), replay_node_step - trace["offset"]),
        )
        visible_nodes = set(trace["explored_order"][:trace_limit])
        for parent, child in trace["explored_edges"]:
            if child not in visible_nodes:
                continue
            parent_center = (
                bx + parent[1] * cell_sz + cell_sz // 2,
                by + parent[0] * cell_sz + cell_sz // 2,
            )
            child_center = (
                bx + child[1] * cell_sz + cell_sz // 2,
                by + child[0] * cell_sz + cell_sz // 2,
            )
            pygame.draw.line(screen, path_color, parent_center, child_center, 2)

        for order, (row, col) in enumerate(trace["explored_order"][:trace_limit], start=1):
            center = (
                bx + col * cell_sz + cell_sz // 2,
                by + row * cell_sz + cell_sz // 2,
            )
            pygame.draw.circle(screen, path_color, center, 3)
            label = tree_node_font.render(str(trace["offset"] + order), True, TEXT_COLOR)
            screen.blit(label, label.get_rect(center=center))

        if trace_limit:
            root_row, root_col = trace["explored_order"][0]
            root_center = (
                bx + root_col * cell_sz + cell_sz // 2,
                by + root_row * cell_sz + cell_sz // 2,
            )
            pygame.draw.circle(screen, path_color, root_center, 7, 2)

    _ = current_pos


def draw_dual_replay():
    screen.fill(BACKGROUND)
    draw_text("PERBANDINGAN 2 LAYAR: BFS vs A*", heading_font, SNAKE_DARK, (WIDTH // 2, 34))
    draw_text(
        "Putar ulang rute yang ditempuh BFS (kiri) dan A* (kanan) pada peta yang sama",
        small_font,
        MUTED,
        (WIDTH // 2, 62),
    )

    cell_sz = 24
    board_span = COLS * cell_sz  # 480 px
    left_bx = 95
    right_bx = 645
    by = 112

    draw_panel(pygame.Rect(left_bx - 12, by - 36, board_span + 24, board_span + 48))
    draw_panel(pygame.Rect(right_bx - 12, by - 36, board_span + 24, board_span + 48))

    b_rep = algo_replays["BFS"]
    a_rep = algo_replays["A*"]

    _draw_single_replay_board(
        left_bx,
        by,
        cell_sz,
        "BFS",
        b_rep["trail"] if b_rep else [START_SNAKE[0]],
        b_rep["foods"] if b_rep else [],
        PATH_BFS_COLOR,
    )
    _draw_single_replay_board(
        right_bx,
        by,
        cell_sz,
        "A*",
        a_rep["trail"] if a_rep else [START_SNAKE[0]],
        a_rep["foods"] if a_rep else [],
        PATH_ASTAR_COLOR,
    )

    draw_button("JEDA" if not replay_paused else "PUTAR", replay_toggle_btn, font_obj=small_btn_font)
    draw_button("ULANG REPLAY", replay_restart_btn, font_obj=small_btn_font)
    draw_button("KEMBALI KE HASIL", replay_back_btn, custom_bg=PURPLE, font_obj=small_btn_font)


# ------------------------------------------------------------
# Klik Grid di Layar 3 (Taro Makan, Taro Dinding, Hapus Sel)
# ------------------------------------------------------------

def handle_board_click(pos):
    global status_message, original_food_order

    if map_results["BFS"] is not None or map_results["A*"] is not None:
        status_message = "Peta dikunci agar perbandingan BFS & A* adil. Klik RESET untuk ubah peta."
        return

    if BOARD_X <= pos[0] < BOARD_X + COLS * CELL_SIZE and BOARD_Y <= pos[1] < BOARD_Y + ROWS * CELL_SIZE:
        col = (pos[0] - BOARD_X) // CELL_SIZE
        row = (pos[1] - BOARD_Y) // CELL_SIZE
        cell = (row, col)
        if cell in START_SNAKE:
            return

        if placement_mode == "FOOD":
            if cell in board.obstacles:
                status_message = "Kotak tersebut sudah ditempati dinding."
                return
            if cell in food_mgr.items:
                food_mgr.remove_food(cell)
            elif len(food_mgr.items) < food_count:
                food_mgr.add_food(cell)
            else:
                status_message = (
                    f"Maksimal {food_count} makanan sudah terpasang. Gunakan 'Hapus Sel' jika ingin pindah."
                )
                return
            original_food_order = list(food_mgr.items)

        elif placement_mode == "WALL":
            if cell in food_mgr.items:
                status_message = "Kotak tersebut sudah ditempati makanan."
                return
            if cell in board.obstacles:
                board.remove_obstacle(cell)
            elif len(board.obstacles) < obstacle_count:
                board.add_obstacle(cell, forbidden=set(START_SNAKE))
            else:
                status_message = (
                    f"Maksimal {obstacle_count} dinding sudah terpasang. Gunakan 'Hapus Sel' jika ingin pindah."
                )
                return

        elif placement_mode == "ERASE":
            board.remove_obstacle(cell)
            food_mgr.remove_food(cell)
            original_food_order = list(food_mgr.items)

        prepare_round_paths(auto_start=False)


# ------------------------------------------------------------
# Loop Utama Aplikasi
# ------------------------------------------------------------

def main():
    global running, state, first_algo, current_algo, placement_mode
    global food_count, obstacle_count, paused, move_timer, status_message
    global replay_paused, replay_timer, replay_step, replay_node_step

    print("Snake Pathfinder berjalan...", flush=True)

    while running:
        dt = clock.tick(60)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                pos = event.pos

                if state == "MENU":
                    if start_button.collidepoint(pos):
                        state = "CONFIG"

                elif state == "CONFIG":
                    if bfs_choice_btn.collidepoint(pos):
                        first_algo = "BFS"
                    elif astar_choice_btn.collidepoint(pos):
                        first_algo = "A*"
                    elif food_minus_btn.collidepoint(pos):
                        food_count = max(1, food_count - 1)
                    elif food_plus_btn.collidepoint(pos):
                        food_count = min(10, food_count + 1)
                    elif obs_minus_btn.collidepoint(pos):
                        obstacle_count = max(0, obstacle_count - 1)
                    elif obs_plus_btn.collidepoint(pos):
                        obstacle_count = min(40, obstacle_count + 1)
                    elif next_button.collidepoint(pos):
                        initialize_empty_arena()
                        state = "PLAYING"
                    elif config_back_btn.collidepoint(pos):
                        state = "MENU"

                elif state == "PLAYING":
                    other_algo = "A*" if current_algo == "BFS" else "BFS"
                    both_done = map_results["BFS"] is not None and map_results["A*"] is not None

                    if game_back_btn.collidepoint(pos):
                        state = "CONFIG"
                    elif taro_makan_btn.collidepoint(pos):
                        placement_mode = "FOOD"
                    elif taro_dinding_btn.collidepoint(pos):
                        placement_mode = "WALL"
                    elif hapus_sel_btn.collidepoint(pos):
                        placement_mode = "ERASE"
                    elif stop_button.collidepoint(pos):
                        paused = True
                    elif go_button.collidepoint(pos):
                        if not food_mgr.items:
                            status_message = "Taruh minimal 1 makanan terlebih dahulu sebelum menekan GO."
                        elif not round_done:
                            paused = False
                    elif next_algo_btn.collidepoint(pos) and round_done and map_results[other_algo] is None:
                        current_algo = other_algo
                        prepare_round_paths(auto_start=True)
                    elif reset_round_btn.collidepoint(pos):
                        current_algo = first_algo
                        map_results["BFS"] = None
                        map_results["A*"] = None
                        algo_replays["BFS"] = None
                        algo_replays["A*"] = None
                        prepare_round_paths(auto_start=False)
                    elif hasil_table_btn.collidepoint(pos) and both_done:
                        state = "RESULTS"
                    else:
                        handle_board_click(pos)

                elif state == "RESULTS":
                    if view_dual_results_btn.collidepoint(pos) and algo_replays["BFS"] and algo_replays["A*"]:
                        start_dual_replay()
                    elif again_button.collidepoint(pos):
                        state = "CONFIG"
                    elif results_back_btn.collidepoint(pos):
                        state = "PLAYING"

                elif state == "REPLAY_DUAL":
                    if replay_toggle_btn.collidepoint(pos):
                        replay_paused = not replay_paused
                    elif replay_restart_btn.collidepoint(pos):
                        replay_step = 0
                        replay_node_step = 0
                        replay_timer = 0
                        replay_paused = False
                    elif replay_back_btn.collidepoint(pos):
                        state = "RESULTS"

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    if state == "REPLAY_DUAL":
                        state = "RESULTS"
                    elif state == "PLAYING":
                        state = "CONFIG"
                    elif state in ("CONFIG", "RESULTS"):
                        state = "MENU"
                elif state == "PLAYING":
                    if event.key == pygame.K_SPACE and not round_done and food_mgr.items:
                        paused = not paused
                    elif event.key == pygame.K_r:
                        current_algo = first_algo
                        map_results["BFS"] = None
                        map_results["A*"] = None
                        algo_replays["BFS"] = None
                        algo_replays["A*"] = None
                        prepare_round_paths(auto_start=False)
                elif state == "REPLAY_DUAL":
                    if event.key == pygame.K_SPACE:
                        replay_paused = not replay_paused

        if state == "PLAYING" and not paused and not round_done:
            move_timer += dt
            if move_timer >= MOVE_DELAY:
                step_simulation()
                move_timer = 0

        elif state == "REPLAY_DUAL" and not replay_paused:
            replay_timer += dt
            if replay_timer >= MOVE_DELAY:
                replay_timer = 0
                if replay_step < replay_max_steps:
                    replay_step += 1
                if replay_node_step < replay_max_nodes:
                    replay_node_step = min(replay_node_step + 20, replay_max_nodes)

        if state == "MENU":
            draw_menu()
        elif state == "CONFIG":
            draw_config()
        elif state == "PLAYING":
            draw_game()
        elif state == "RESULTS":
            draw_results()
        elif state == "REPLAY_DUAL":
            draw_dual_replay()

        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
