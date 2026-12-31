WALKABLE_CELL = "."
BLOCKED_CELL = "#"
FIRST_FLOOR = 1
SECOND_FLOOR = 2


class GameState:
    def __init__(self,
                 floors: dict[int, list[str]],
                 floor: int,
                 row: int,
                 col: int,
                 key_position: tuple[int, int, int],
                 exit_position: tuple[int, int, int]
                 ) -> None:
        self.floors = floors
        self.floor = floor
        self.row = row
        self.col = col
        self.key_position = key_position
        self.exit_position = exit_position
        self.has_key = False

    def is_walkable(self, floor: int, row: int, col: int) -> bool:
        floor_map = self.floors[floor]
        if 0 <= row < len(floor_map):
            if 0 <= col < len(floor_map[row]):
                return floor_map[row][col] == WALKABLE_CELL
        return False

    def move(self, delta_row: int, delta_col: int) -> bool:
        next_row = self.row + delta_row
        next_col = self.col + delta_col
        if self.is_walkable(self.floor, next_row, next_col):
            self.row = next_row
            self.col = next_col
            self.pick_up_key_if_present()
            return True
        return False

    def switch_floor(self) -> bool:
        next_floor = FIRST_FLOOR if self.floor == SECOND_FLOOR else SECOND_FLOOR
        if self.is_walkable(next_floor, self.row, self.col):
            self.floor = next_floor
            self.pick_up_key_if_present()
            return True
        return False

    def pick_up_key_if_present(self) -> None:
        if (self.floor, self.row, self.col) == self.key_position:
            self.has_key = True

    def is_level_complete(self) -> bool:
        ...

    def activate_lever(self) -> bool:
        ...
