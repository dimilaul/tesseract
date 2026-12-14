# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Dimi Laul

import random

from tesseract.board_model import BoardModel
from tesseract.board_status import BoardStatus
from tesseract.board_command import BoardCommand

class Puzzle15BoardModel(BoardModel):
    DEFAULT_NUMBER_OF_SHUFFLE_MOVES = 5

    def __init__(self, size_x=2, size_y=2, size_z=2, size_t=2):
        super().__init__(size_x, size_y, size_z, size_t)
        self._number_of_shuffle_moves = self.DEFAULT_NUMBER_OF_SHUFFLE_MOVES
        self._set_initial_array_values()

    def _initial_value(self, x: int, y: int, z: int, t: int) -> int:
        return t * self._size_z * self._size_y * self._size_x + z * self._size_y * self._size_x + y * self._size_x + x + 1

    def _set_initial_array_values(self)->None:
        for x in range(0, self._size_x):
            for y in range(0, self._size_y):
                for z in range(0, self._size_z):
                    for t in range(0, self._size_t):
                        value = self._initial_value(x, y, z, t)
                        self.set_cell(x, y, z, t, value)
        self._empty_cell_position = 15


    def is_solved(self) -> bool:
        for x in range(0, self._size_x):
            for y in range(0, self._size_y):
                for z in range(0, self._size_z):
                    for t in range(0, self._size_t):
                        expected_value = self._initial_value(x, y, z, t)
                        if self.get_cell(x, y, z, t) != expected_value:
                            return False
        return True

    def verify_and_report_solved(self)->None:
        if self.is_solved():
            self.set_status(BoardStatus.SOLVED)
        else:
            self.set_status(BoardStatus.GAMEPLAY)

    def can_move_up(self)->bool:
        _, y, _, _ = self.position_to_coordinates(self._empty_cell_position)
        return y < self._size_y - 1

    def can_move_down(self)->bool:
        _, y, _, _ = self.position_to_coordinates(self._empty_cell_position)
        return y > 0
       
    def can_move_left(self)->bool:
        x, _, _, _ = self.position_to_coordinates(self._empty_cell_position)
        return x < self._size_x - 1 

    def can_move_right(self)->bool:
        x, _, _, _ = self.position_to_coordinates(self._empty_cell_position)
        return x > 0    

    def can_move_upsq(self)->bool:
        _, _, _, t = self.position_to_coordinates(self._empty_cell_position)
        return t < self._size_t - 1

    def can_move_downsq(self)->bool:
        _, _, _, t = self.position_to_coordinates(self._empty_cell_position)
        return t > 0

    def can_move_leftsq(self)->bool:
        _, _, z, _ = self.position_to_coordinates(self._empty_cell_position)
        return z < self._size_z - 1

    def can_move_rightsq(self)->bool:
        _, _, z, _ = self.position_to_coordinates(self._empty_cell_position)
        return z > 0

    def _switch_empty_position(self, new_empty_position: int)->None:
        self._array[self._empty_cell_position] = self._array[new_empty_position]
        self._array[new_empty_position] = 16
        self._empty_cell_position = new_empty_position
    
    def move_up(self)->None:
        x, y, z, t = self.position_to_coordinates(self._empty_cell_position)
        y += 1
        new_empty_position = self.coordinates_to_position(x, y, z, t)
        self._switch_empty_position(new_empty_position)

    def move_down(self)->None:
        x, y, z, t = self.position_to_coordinates(self._empty_cell_position)
        y -= 1
        new_empty_position = self.coordinates_to_position(x, y, z, t)
        self._switch_empty_position(new_empty_position)
        
    def move_left(self)->None:
        x, y, z, t = self.position_to_coordinates(self._empty_cell_position)
        x += 1
        new_empty_position = self.coordinates_to_position(x, y, z, t)
        self._switch_empty_position(new_empty_position)

    def move_right(self)->None:
        x, y, z, t = self.position_to_coordinates(self._empty_cell_position)
        x -= 1
        new_empty_position = self.coordinates_to_position(x, y, z, t)
        self._switch_empty_position(new_empty_position)

    def move_upsq(self)->None:
        x, y, z, t = self.position_to_coordinates(self._empty_cell_position)
        t += 1
        new_empty_position = self.coordinates_to_position(x, y, z, t)
        self._switch_empty_position(new_empty_position)

    def move_downsq(self)->None:
        x, y, z, t = self.position_to_coordinates(self._empty_cell_position)
        t -= 1
        new_empty_position = self.coordinates_to_position(x, y, z, t)
        self._switch_empty_position(new_empty_position)

    def move_leftsq(self)->None:
        x, y, z, t = self.position_to_coordinates(self._empty_cell_position)
        z += 1
        new_empty_position = self.coordinates_to_position(x, y, z, t)
        self._switch_empty_position(new_empty_position)

    def move_rightsq(self)->None:
        x, y, z, t = self.position_to_coordinates(self._empty_cell_position)
        z -= 1
        new_empty_position = self.coordinates_to_position(x, y, z, t)
        self._switch_empty_position(new_empty_position)

    def move(self, board_cmd: BoardCommand)->None:
        if board_cmd == BoardCommand.MOVE_LEFT:
            self.move_left()
        elif board_cmd == BoardCommand.MOVE_RIGHT:
            self.move_right()
        elif board_cmd == BoardCommand.MOVE_UP:
            self.move_up()
        elif board_cmd == BoardCommand.MOVE_DOWN:
            self.move_down()
        elif board_cmd == BoardCommand.MOVE_LEFTSQ:
            self.move_leftsq()
        elif board_cmd == BoardCommand.MOVE_RIGHTSQ:
            self.move_rightsq()
        elif board_cmd == BoardCommand.MOVE_UPSQ:
            self.move_upsq()
        elif board_cmd == BoardCommand.MOVE_DOWNSQ:
            self.move_downsq()
        self.verify_and_report_solved()

    def allowed_move(self, board_cmd: BoardCommand)->bool:
        if board_cmd == BoardCommand.MOVE_LEFT:
            return self.can_move_left()
        elif board_cmd == BoardCommand.MOVE_RIGHT:
            return self.can_move_right()
        elif board_cmd == BoardCommand.MOVE_UP:
            return self.can_move_up()
        elif board_cmd == BoardCommand.MOVE_DOWN:
            return self.can_move_down()
        elif board_cmd == BoardCommand.MOVE_LEFTSQ:
            return self.can_move_leftsq()
        elif board_cmd == BoardCommand.MOVE_RIGHTSQ:
            return self.can_move_rightsq()
        elif board_cmd == BoardCommand.MOVE_UPSQ:
            return self.can_move_upsq()
        elif board_cmd == BoardCommand.MOVE_DOWNSQ:
            return self.can_move_downsq()
        return False

    def _choose_random_command(self, rnd_num: int)->BoardCommand:
        if rnd_num == 0:
            return BoardCommand.MOVE_UP
        if rnd_num == 1:
            return BoardCommand.MOVE_DOWN
        if rnd_num == 2:
            return BoardCommand.MOVE_LEFT
        if rnd_num == 3:
            return BoardCommand.MOVE_RIGHT
        if rnd_num == 4:
            return BoardCommand.MOVE_UPSQ
        if rnd_num == 5:
            return BoardCommand.MOVE_DOWNSQ
        if rnd_num == 6:
            return BoardCommand.MOVE_LEFTSQ
        if rnd_num == 7:
            return BoardCommand.MOVE_RIGHTSQ
        return BoardCommand.NOP
    
    def shuffle(self)->None:
        for move in range(self._number_of_shuffle_moves):
            range_size = 8 if self._size_x == 2 else 4
            cmd = self._choose_random_command(random.sample(range(8), 1)[0])
            if self.allowed_move(cmd):
                self.move(cmd)

    def order(self)->None:
        self._set_initial_array_values()

    def increase_shuffle_moves(self)->None:
        if self._number_of_shuffle_moves < 300:
            self._number_of_shuffle_moves *= 2

    def decrease_shuffle_moves(self)->None:
        if self._number_of_shuffle_moves > 5:
            self._number_of_shuffle_moves //= 2

    def get_number_of_shuffle_moves(self)->int:
        return self._number_of_shuffle_moves

    def neighbours_to_empty_position(self)->list[tuple[int, int, int, int]]:
        neighbours = []
        for neighbour in self._get_neighbour_positions(self._empty_cell_position):
            neighbours.append(self.position_to_coordinates(neighbour))

    def is_neighbour_to_empty_cell(self, x: int, y: int, z: int, t: int)->bool:
        x0, y0, z0, t0 = self.position_to_coordinates(self._empty_cell_position)
        return self.is_neighbour(x0, y0, z0, t0, x, y, z, t)
