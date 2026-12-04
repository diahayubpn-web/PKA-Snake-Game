"""Data dan aturan pergerakan ular."""


class Snake:
    """Mengelola segmen tubuh dan pergerakan ular pada grid."""

    def __init__(self, start_segments=None):
        self.start_segments = list(start_segments or [(10, 4), (10, 3), (10, 2)])
        self.segments = list(self.start_segments)
        self.direction = (0, 1)

    def reset(self):
        self.segments = list(self.start_segments)
        self.direction = (0, 1)

    @property
    def head(self):
        return self.segments[0]

    def move_to(self, next_pos, board, eat=False):
        if board.is_blocked(next_pos):
            return False
        body = self.segments if eat else self.segments[:-1]
        if next_pos in body:
            return False

        self.direction = (
            next_pos[0] - self.head[0],
            next_pos[1] - self.head[1],
        )
        self.segments.insert(0, next_pos)
        if not eat:
            self.segments.pop()
        return True