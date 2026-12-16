# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Dimi Laul

import random

from tesseract.board_command import BoardCommand
from tesseract.board_model import BoardModel
from tesseract.board_status import BoardStatus
from tesseract.snake.snake_cell import SnakeCell


class SnakeModel(BoardModel):
    def __init__(self, size_x: int, size_y: int, size_z: int, size_t: int):
        super().__init__(size_x, size_y, size_z, size_t)
        self.init(size_x, size_y, size_z, size_t)

    def init(self, size_x: int, size_y: int, size_z: int, size_t: int):
        self._snake_positions = [0]
        if self._array:
            self._array[0] = SnakeCell.HEAD.value
        self._score = 0
        self._move = BoardCommand.MOVE_RIGHT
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

    def move(self, move):
        self._move = move
        head_position = self._snake_positions[-1]
        head_position_coords = self.position_to_coordinates(head_position)
        new_head_position_coords = list(head_position_coords)

        if move == BoardCommand.MOVE_LEFT:
            new_head_position_coords[0] -= 1
            if new_head_position_coords[0] == -1:
                new_head_position_coords[0] = self._size_x - 1
        elif move == BoardCommand.MOVE_RIGHT:
            new_head_position_coords[0] += 1
            if new_head_position_coords[0] == self._size_x:
                new_head_position_coords[0] = 0

        new_head_position = self.coordinates_to_position(*new_head_position_coords)
        self._snake_positions.append(new_head_position)
        status = BoardStatus.GAMEPLAY
        if self._ate(new_head_position):
            status = BoardStatus.ATE
        elif self._crashed(new_head_position):
            status = BoardStatus.LOST
        self._array[head_position] = SnakeCell.TAIL.value
        self._array[new_head_position] = SnakeCell.HEAD.value
        self._status = self.report_status(status)

    def report_status(self, status: BoardStatus)->BoardStatus:
        # TODO: emit
        return status

    def _ate(self, new_head_position: int)->bool:
        return False

    def _crashed(self, new_head_position: int)->bool:
        return False

    def get_move(self)->BoardCommand:
        return self._move

    def allowed_move(self, move: BoardCommand):
        return False
