# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Dimi Laul

import sys

from tesseract.board_model import BoardModel
from tesseract.board_controller import BoardController
from tesseract.board_command import BoardCommand
from tesseract.virtual_screen.virtual_screen_board_view import VirtualScreenBoardView

from tesseract.tui.terminal_screen import TerminalScreenRenderer
from tesseract.virtual_screen.virtual_textual_screen import VirtualTextualScreen

from tesseract.tui.keyboard_control import KeyboardControl

class SnakeModel(BoardModel):
    pass

class SnakeController(BoardController):
    pass

class SnakeView(VirtualScreenBoardView):
    pass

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
        self._screen = VirtualTextualScreen(80, 73)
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