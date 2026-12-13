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
        
    def is_legal(self, board_cmd: BoardCommand)->bool:
        if board_cmd in [BoardCommand.NOP,
                         BoardCommand.SHUFFLE,
                         BoardCommand.ORDER,
                         BoardCommand.REVERSE_CONTROLS,
                         BoardCommand.FLAT_VIEW,
                         BoardCommand.INCREASE_SHUFFLE,
                         BoardCommand.DECREASE_SHUFFLE
                         ]:
            return True
        if board_cmd in [BoardCommand.MOVE_UP,
                         BoardCommand.MOVE_DOWN,
                         BoardCommand.MOVE_LEFT,
                         BoardCommand.MOVE_RIGHT,
                         BoardCommand.MOVE_UPSQ,
                         BoardCommand.MOVE_DOWNSQ,
                         BoardCommand.MOVE_LEFTSQ,
                         BoardCommand.MOVE_RIGHTSQ,
                         ]:
            if self.should_flip_command():
                board_cmd = self.flip_command(board_cmd)
            return self._board_model.allowed_move(board_cmd)
        
        return False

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

