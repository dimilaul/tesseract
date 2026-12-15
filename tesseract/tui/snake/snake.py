# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Dimi Laul

import sys
import random
from enum import Enum

from tesseract.board_model import BoardModel
from tesseract.board_controller import BoardController
from tesseract.board_command import BoardCommand
from tesseract.board_status import BoardStatus
from tesseract.virtual_screen.virtual_screen_board_view import VirtualScreenBoardView

from tesseract.tui.terminal_screen import TerminalScreenRenderer
from tesseract.virtual_screen.virtual_text_screen import VirtualTextScreen

from tesseract.tui.keyboard_control import KeyboardControl

from tesseract.virtual_screen.text_color import TextColor

class SnakeCell(Enum):
    EMPTY = 0
    HEAD = 1
    TAIL = 2
    FOOD = 3

class SnakeModel(BoardModel):
    def __init__(self, size_x: int, size_y: int, size_z: int, size_t: int):
        super().__init__(size_x, size_y, size_z, size_t)
        self.init(size_x, size_y, size_z, size_t)

    def init(self, size_x: int, size_y: int, size_z: int, size_t: int):
        self._snake_positions = [0]
        if self._array:
            self._array[0] = SnakeCell.HEAD.value
        self._score = 0
        self._next_move = BoardCommand.MOVE_RIGHT
        self._place_food()

    def _place_food(self)->bool:
        non_snake_positions = [i for i in range(len(self._array)) if self._array[i] == SnakeCell.EMPTY.value]
        if not non_snake_positions:
            return False
        food_position = random.choice(non_snake_positions)
        self._array[food_position] = SnakeCell.FOOD.value
        return True

    def get_score(self)->int:
        return self._score

    def move(self):
        pass



class SnakeController(BoardController):
    def __init__(self, model: SnakeModel):
        super().__init__(model)

    def is_timer_legal(self):
        return True

    def timer(self)->bool:
        self._report_lost()
        return True


class SnakeView(VirtualScreenBoardView):
    def __init__(self, board_controller, virtual_screen, cell_size = 1, cell_left_diag_span = 2, cell_right_diag_span = 1):
        super().__init__(board_controller, virtual_screen, cell_size, cell_left_diag_span, cell_right_diag_span)
        if self.get_board_model().get_size_t() == 1:
            self._shift_y = 10
        if self.get_board_model().get_size_z() == 1:
            self._shift_x = 10

    def _render_cell_value(self, screen_x, screen_y, value, x, y, z, t):
        bg: TextColor = TextColor.BLACK
        fg: TextColor = TextColor.WHITE
        symbol: str = " "
        if value == SnakeCell.HEAD.value:
            fg = TextColor.ORANGE
            symbol = "%"
        elif value == SnakeCell.TAIL.value:
            fg = TextColor.YELLOW
            symbol = "#"
        elif value == SnakeCell.FOOD.value:
            fg = TextColor.GREEN
            symbol = "@"
        self._screen.set_cell(screen_x, screen_y, symbol, bg, fg)
        

class SnakeTui:
    def __init__(self, dimensions: list[int]):
        self._size_x = 1
        self._size_y = 1
        self._size_z = 1
        self._size_t = 1
        if len(dimensions) > 4:
            raise Exception("Accepting 0 to 4 dimensions")
        if len(dimensions) > 0:
            self._size_x = dimensions[0]
        if len(dimensions) > 1:
            self._size_y = dimensions[1]
        if len(dimensions) > 2:
            self._size_z = dimensions[2]
        if len(dimensions) > 3:
            self._size_t = dimensions[3]
        self._model = SnakeModel(self._size_x, self._size_y, self._size_z, self._size_t)
        self._controller = SnakeController(self._model)
        self._screen = VirtualTextScreen(80, 73)
        self._view = SnakeView(self._controller, self._screen, cell_left_diag_span=2, cell_right_diag_span=1)
    
        _ = TerminalScreenRenderer(self._screen)
        self._view.render()

    def run(self):
        keyboard_control = KeyboardControl()
        while True:
            cmd = keyboard_control.get_next_command_from_input()
            if cmd != BoardCommand.NOP:
                self._controller.process_command(cmd)


def main():
    dimensions = [int(x) for x in sys.argv[1:]]
    snake_tui = SnakeTui(dimensions)
    snake_tui.run()

if __name__ == "__main__":
    main()