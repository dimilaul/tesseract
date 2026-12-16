# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Dimi Laul

from tesseract.board_status import BoardStatus
from tesseract.board_command import BoardCommand

class BoardModel:
    """
    Generic 4D model of a board as a linear int array with tensor representation of the content
    """
    def empty_array(self)->list[int]:
        return [0 for _ in range(0, self._size_x * self._size_y * self._size_z * self._size_t)]
        
    def _initialize_array(self)->None:
        self._array = self.empty_array()
        
    def __init__(self, size_x, size_y, size_z, size_t):
        self._size_x = size_x
        self._size_y = size_y
        self._size_z = size_z
        self._size_t = size_t
        self._initialize_array()
        self._status = BoardStatus.INITIAL

    def get_size_x(self)->int:
        return self._size_x

    def get_size_y(self)->int:
        return self._size_y

    def get_size_z(self)->int:
        return self._size_z

    def get_size_t(self)->int:
        return self._size_t

    def set_status(self, status: BoardStatus)->None:
        self._status = status

    def get_status(self)->BoardStatus:
        return self._status
        
    def position_to_coordinates(self, position: int)->tuple[int, int, int, int]:
        square_position = position // (self._size_x * self._size_y)
        inside_square_position = position % (self._size_x * self._size_y)

        x = inside_square_position % self._size_x
        y = inside_square_position // self._size_x

        z = square_position % self._size_z
        t = square_position // self._size_z

        return (x, y, z, t)

    def coordinates_to_position(self, x: int, y: int, z: int, t: int)->int:
        square_position = t * self._size_z + z
        position_inside_square = y * self._size_x + x
        return square_position * self._size_x * self._size_y + position_inside_square
    
    def set_cell(self, x, y, z, t, value):
        position = self.coordinates_to_position(x, y, z, t)
        self._array[position] = value
        
    def get_cell(self, x, y, z, t)->int:
        position = self.coordinates_to_position(x, y, z, t)
        return self._array[position]

    def is_neighbour(self, x0: int, y0: int, z0: int, t0: int, x: int, y: int, z: int, t: int)->bool:
        return abs(x - x0) + abs(y - y0) + abs(z - z0) + abs (t - t0) == 1


    def _get_neighbour_positions(self, the_position: int)->list[int]:
        x0, y0, z0, t0 = self.position_to_coordinates(the_position)
        neighbours = []
        for position in range(0, len(self._array)):
            if position == the_position:
                continue
            x, y, z, t = self.position_to_coordinates(position)
            if self.are_neighbours(x0, y0, z0, t0, x, y, z, t):
                neighbours.append(position)
        return neighbours

    def allowed_move(self, move: BoardCommand)->bool:
        return False
