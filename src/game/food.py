"""Pengelolaan posisi makanan aktif."""


class Food:
    """Menjaga urutan target makanan."""

    def __init__(self):
        self.items = []
        self.active_index = 0

    def clear(self):
        self.items.clear()
        self.active_index = 0

    def set_foods(self, food_list):
        self.items = list(food_list)
        self.active_index = 0

    def add_food(self, pos):
        if pos not in self.items:
            self.items.append(pos)
            return True
        return False

    def remove_food(self, pos):
        if pos in self.items:
            idx = self.items.index(pos)
            self.items.pop(idx)
            if self.active_index >= len(self.items):
                self.active_index = max(0, len(self.items) - 1)

    @property
    def current(self):
        if 0 <= self.active_index < len(self.items):
            return self.items[self.active_index]
        return None

    @property
    def remaining_count(self):
        return max(0, len(self.items) - self.active_index)

    def advance_next(self):
        if self.active_index + 1 < len(self.items):
            self.active_index += 1
            return True
        return False

    def reset_progress(self):
        self.active_index = 0