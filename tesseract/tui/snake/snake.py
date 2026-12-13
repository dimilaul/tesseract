# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Dimi Laul

import sys

from tesseract.board_model import BoardModel

class SnakeModel(BoardModel):
    pass

class SnakeTui:
    def __init__(self, dimensions: list[int]):
        self._size_x = 1
        self._size_y = 1
        self._size_z = 1
        self._size_t = 1
        if len(dimensions) < 1 or len(dimensions) > 4:
            raise Exception("Accepting 1 to 4 dimensions")
        self._size_x = dimensions[0]
        if len(dimensions) > 1:
            self._size_y = dimensions[1]
        if len(dimensions) > 2:
            self._size_z = dimensions[2]
        if len(dimensions) > 3:
            self._size_t = dimensions[3]
        print(self._size_x)
        print(self._size_y)
        print(self._size_z)
        print(self._size_t)
        self.snake_model = SnakeModel(self._size_x, self._size_y, self._size_z, self._size_t)

def main():
    dimensions = [int(x) for x in sys.argv[1:]]
    snake_tui = SnakeTui(dimensions)

if __name__ == "__main__":
    main()