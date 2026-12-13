# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Dimi Laul

import sys
from tesseract.board_model import BoardModel

class TicTacToeModel(BoardModel):
    pass

class TicTacToeTui:
    def __init__(self, dimension=4):
        self._size = dimension
        self._model = TicTacToeTui(self._size, self._size, self._size, self._size)

def main():
    dimension = 4
    if len(sys.argv) > 1:
        dimension = int(sys.argv[1])
    tic_tac_toe_tui = TicTacToeTui(dimension)