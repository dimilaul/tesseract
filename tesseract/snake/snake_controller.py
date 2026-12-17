# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Dimi Laul

from tesseract.board_controller import BoardController
from tesseract.board_command import BoardCommand
from tesseract.snake.snake_model import SnakeModel
from tesseract.board_status import BoardStatus


class SnakeController(BoardController):
    def __init__(self, model: SnakeModel):
        super().__init__(model)
        self._next_move = BoardCommand.MOVE_RIGHT

    def is_timer_legal(self):
        return True

    def is_move_legal(self, move):
        if move in [BoardCommand.MOVE_UPSQ, BoardCommand.MOVE_DOWNSQ] and self.get_board_model().get_size_t() < 2:
            return False
        if move in [BoardCommand.MOVE_LEFTSQ, BoardCommand.MOVE_RIGHTSQ] and self.get_board_model().get_size_z() < 2:
            return False
        if move in [BoardCommand.MOVE_UP, BoardCommand.MOVE_DOWN] and self.get_board_model().get_size_y() < 2:
            return False
        if move in [BoardCommand.MOVE_LEFT, BoardCommand.MOVE_RIGHT] and self.get_board_model().get_size_x() < 2:
            return False
        return True

    def timer(self)->bool:
        if self.get_board_model().get_status() in (BoardStatus.SOLVED, BoardStatus.LOST):
            return
        move = self._next_move
        if not self._board_model.allowed_move(move):
            move = self._board_model.get_move()
        self._board_model.move(move)
        return True

    def move(self, move_cmd: BoardCommand)->bool:
        self.get_board_model().set_move(move_cmd)
        return True
