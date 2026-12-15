# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Dimi Laul

from tesseract.board_controller import BoardController
from tesseract.board_command import BoardCommand
from tesseract.puzzle15.puzzle15_board_model import Puzzle15BoardModel

class Puzzle15BoardController(BoardController):
    def __init__(self, model: Puzzle15BoardModel):
        super().__init__(model)
        self._to_flip = False

    def should_flip_command(self)->bool:
        return self._to_flip

    def is_shuffle_command_legal(self, cmd):
        return True

    def is_move_legal(self, move: BoardCommand):
        return self._board_model.allowed_move(move)
 
    def increase_shuffle(self):
        self._board_model.increase_shuffle_moves()
        return True

    def decrease_shuffle(self):
        self._board_model.decrease_shuffle_moves()
        return True

    def order(self):
        self._board_model.order()
        return True

    def shuffle(self):
        self._board_model.shuffle()
        return True

    def move(self, cmd: BoardCommand)->bool:
        self._board_model.move(cmd)
        return True

