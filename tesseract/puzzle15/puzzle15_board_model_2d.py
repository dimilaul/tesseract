# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Dimi Laul

from tesseract.puzzle15.puzzle15_board_model import Puzzle15BoardModel

class Puzzle15BoardModel2D(Puzzle15BoardModel):
    def __init__(self):
        super().__init__(4, 4, 1, 1)