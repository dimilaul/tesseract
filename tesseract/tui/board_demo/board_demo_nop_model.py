# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Dimi Laul

from tesseract.board_model import BoardModel

class BoardDemoNopModel(BoardModel):
    def set_dimensions(self, size_x: int, size_y: int, size_z: int, size_t: int) -> None:
        self._size_x, self._size_y, self._size_z, self._size_t = size_x, size_y, size_z, size_t
        self._initialize_array()