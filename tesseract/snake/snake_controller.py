# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Dimi Laul

from tesseract.board_controller import BoardController
from tesseract.board_command import BoardCommand
from tesseract.snake.snake_model import SnakeModel


class SnakeController(BoardController):
    def __init__(self, model: SnakeModel):
        super().__init__(model)
        self._next_move = BoardCommand.MOVE_RIGHT

    def is_timer_legal(self):
        return True

    def timer(self)->bool:
        move = self._next_move
        if not self._board_model.allowed_move(move):
            move = self._board_model.get_move()
        self._board_model.move(move)
        return True
