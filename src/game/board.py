"""Representasi papan/grid permainan."""

from collections import deque
import random


class Board:
    """Mengelola grid, batas papan, dan penempatan rintangan."""

    def __init__(self, rows=20, cols=20):
        self.rows = rows
        self.cols = cols
        self.obstacles = set()

    def is_inside(self, pos):
        row, col = pos
        return 0 <= row < self.rows and 0 <= col < self.cols

    def is_blocked(self, pos):
        return (not self.is_inside(pos)) or (pos in self.obstacles)

    def clear(self):
        self.obstacles.clear()

    def toggle_obstacle(self, pos, forbidden=None):
        if forbidden and pos in forbidden:
            return
        if not self.is_inside(pos):
            return
        if pos in self.obstacles:
            self.obstacles.remove(pos)
        else:
            self.obstacles.add(pos)

    def add_obstacle(self, pos, forbidden=None):
        if forbidden and pos in forbidden:
            return False
        if self.is_inside(pos):
            self.obstacles.add(pos)
            return True
        return False

    def remove_obstacle(self, pos):
        self.obstacles.discard(pos)

    def generate_map(self, obstacle_count, food_count, start_snake):
        """Membagi rintangan secara merata di 4 kuadran papan dan memilih makanan terjangkau."""
        start_head = start_snake[0]
        forbidden = set(start_snake)

        sr_cnt, sc_cnt = 2, 2
        r_step, c_step = self.rows // sr_cnt, self.cols // sc_cnt

        for _ in range(120):
            candidate_obs = set()
            per_sec = obstacle_count // 4
            rem = obstacle_count % 4
            sectors = [(sr, sc) for sr in range(sr_cnt) for sc in range(sc_cnt)]
            random.shuffle(sectors)

            for idx, (sr, sc) in enumerate(sectors):
                target = per_sec + (1 if idx < rem else 0)
                r_end = (sr + 1) * r_step if sr < sr_cnt - 1 else self.rows
                c_end = (sc + 1) * c_step if sc < sc_cnt - 1 else self.cols
                cells = [
                    (r, c)
                    for r in range(sr * r_step, r_end)
                    for c in range(sc * c_step, c_end)
                    if (r, c) not in forbidden
                ]
                if cells:
                    candidate_obs.update(
                        random.sample(cells, min(target, len(cells)))
                    )

            visited = {start_head}
            queue = deque([start_head])
            while queue:
                r, c = queue.popleft()
                for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                    nr, nc = r + dr, c + dc
                    nxt = (nr, nc)
                    if (
                        0 <= nr < self.rows
                        and 0 <= nc < self.cols
                        and nxt not in candidate_obs
                        and nxt not in visited
                    ):
                        visited.add(nxt)
                        queue.append(nxt)

            min_dist = (self.rows + self.cols) // 4
            valid_foods = [
                cell
                for cell in visited
                if cell not in forbidden
                and abs(cell[0] - start_head[0]) + abs(cell[1] - start_head[1]) >= min_dist
            ]
            if len(valid_foods) >= max(1, food_count):
                self.obstacles = candidate_obs
                return random.sample(valid_foods, max(1, food_count))

        self.obstacles.clear()
        empty = [
            (r, c)
            for r in range(self.rows)
            for c in range(self.cols)
            if (r, c) not in forbidden
        ]
        random.shuffle(empty)
        for _ in range(min(obstacle_count, max(0, len(empty) - food_count))):
            self.obstacles.add(empty.pop())
        return empty[: max(1, food_count)]