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

    def set_move(self, move_cmd: BoardCommand)->None:
        self._move = move_cmd

    def move(self, move_cmd):
        self._move = move_cmd
        head_position = self._snake_positions[0]
        head_position_coords = self.position_to_coordinates(head_position)
        new_head_position_coords = list(head_position_coords)

        coord_to_change: int = 0
        positive_move: bool = True
        size_in_dir: int = 0

        if move_cmd in [BoardCommand.MOVE_LEFT, BoardCommand.MOVE_RIGHT]:
            coord_to_change = 0
            size_in_dir = self._size_x
        elif move_cmd in [BoardCommand.MOVE_UP, BoardCommand.MOVE_DOWN]:
            coord_to_change = 1
            size_in_dir = self._size_y
        elif move_cmd in [BoardCommand.MOVE_LEFTSQ, BoardCommand.MOVE_RIGHTSQ]:
            coord_to_change = 2
            size_in_dir = self._size_z
        elif move_cmd in [BoardCommand.MOVE_UPSQ, BoardCommand.MOVE_DOWNSQ]:
            coord_to_change = 3
            size_in_dir = self._size_t

        if move_cmd in [BoardCommand.MOVE_LEFT, BoardCommand.MOVE_UP, BoardCommand.MOVE_LEFTSQ, BoardCommand.MOVE_UPSQ]:
            positive_move = False

        if positive_move:
            new_head_position_coords[coord_to_change] += 1
            if new_head_position_coords[coord_to_change] == size_in_dir:
                new_head_position_coords[coord_to_change] = 0
        else:
            new_head_position_coords[coord_to_change] -= 1
            if new_head_position_coords[coord_to_change] == -1:
                new_head_position_coords[coord_to_change] = size_in_dir - 1

        new_head_position = self.coordinates_to_position(*new_head_position_coords)
        status = BoardStatus.GAMEPLAY
        if self._crashed(new_head_position):
            status = BoardStatus.LOST
        else:
            snake_length_to_move = len(self._snake_positions)
            leaving_position = self._snake_positions[-1]
            if self._ate(new_head_position):
                status = BoardStatus.ATE
                self._snake_positions.append(-1)
            else:
                status = BoardStatus.GAMEPLAY
                snake_length_to_move -= 1
            for i in range(snake_length_to_move):
                self._snake_positions[i + 1] = self._snake_positions[i]
            self._snake_positions[0] = new_head_position
            self._array[new_head_position] = SnakeCell.HEAD.value
            if status != BoardStatus.ATE:
                self._array[leaving_position] = SnakeCell.EMPTY.value
            if len(self._snake_positions) > 1:
                self._array[head_position] = SnakeCell.TAIL.value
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
