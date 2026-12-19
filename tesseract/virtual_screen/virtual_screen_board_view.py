# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Dimi Laul

from enum import Enum
from tesseract.board_model import BoardModel
from tesseract.board_controller import BoardController
from tesseract.board_command import BoardCommand
from tesseract.event_queue import ModelChangedEvent
from tesseract.virtual_screen.virtual_text_screen import VirtualTextScreen
from tesseract.virtual_screen.text_color import TextColor
from tesseract.board_status import BoardStatus

class VirtualScreenBoardView:
    """
    Generic ASCII-graphical representation of a 4D board
    """
    def __init__(self,
        board_controller: BoardController,
        virtual_screen: VirtualTextScreen,
        cell_size: int = 1,
        cell_left_diag_span: int = 0,
        cell_right_diag_span: int = 0):
        
        self._screen = virtual_screen
        self._cell_size = cell_size
        self._cell_left_diag_span = cell_left_diag_span
        self._cell_right_diag_span = cell_right_diag_span
        self._board_controller = board_controller
        self._event_queue = board_controller.get_event_queue()
        self._gap_x = 0 if self._cell_right_diag_span else 1
        self._gap_y = 0 if self._cell_left_diag_span else 1

        self._shift_x = 0
        self._shift_y = 0

        if self._event_queue is not None:
            self._event_queue.subscribe(self._on_model_changed)

        self.clear()

    def set_shift_x(self, shift_x: int)->None:
        self._shift_x = shift_x

    def set_shift_y(self, shift_y: int)->None:
        self._shift_y = shift_y

    def _on_model_changed(self, event: ModelChangedEvent) -> None:
        if not isinstance(event, ModelChangedEvent):
            return
        if event.model is not None and event.model is not self._board_controller.get_board_model():
            return
        self.render()
        
    def clear(self)->None:
        self._screen.clear()
        
    def render(self)->None:
        self._render_board()
        self._screen.render()

    def is_legal(self, board_cmd: BoardCommand)->bool:
        return self._board_controller.is_legal(board_cmd)
        
    def process_command(self, board_cmd: BoardCommand)->None:
        self._board_controller.process_command(board_cmd)
        
    def report_illegal_command(self, board_cmd: BoardCommand)->None:
        pass
        
    def get_screen(self)->VirtualTextScreen:
        return self._screen

    def _render_board(self):
        bg: TextColor = TextColor.BLACK
        if self.get_board_model().get_status() in (BoardStatus.ILLEGAL_MOVE, BoardStatus.LOST):
            bg = TextColor.RED
        elif self.get_board_model().get_status() == BoardStatus.SOLVED:
            bg = TextColor.GREEN
        self._screen.clear(bg)
        self._render_board_frame()
        self._render_instructions(self._is_flat())
        self._render_speed_and_score()

    def _render_speed_and_score(self)->None:
        pass

    def get_board_model(self)->BoardModel:
        return self._board_controller.get_board_model()


    def _square_size(self) -> int:
        square_size = (self._cell_size + 1) * self.get_board_model().get_size_x() + 1 
        return square_size

    def _square_height(self) -> int:
        return (self._cell_size + 1) * self.get_board_model().get_size_y() + 1

    def _get_corner_00(self) -> int:
        corner_00x = max(0, self.get_board_model().get_size_t() - 1) * (self._cell_left_diag_span + self._square_size()) + 1
        corner_00y = 1
        return (corner_00x + self._shift_x, corner_00y + self._shift_y)

    def _render_board_frame(self):
        model = self._board_controller.get_board_model()
        square_s = self._square_size()
        for square_x in range(0, model.get_size_z()):
            for square_y in range(0, model.get_size_t()):
                square_corner_x, square_corner_y = self._get_square_corner(square_x, square_y)
                self._render_board_square(square_x, square_y, square_corner_x, square_corner_y)
                if square_y > 0 and self._cell_left_diag_span > 0 and not self._board_controller.is_flat():
                    self._render_board_left_diagonal(square_x, square_y, square_corner_x, square_corner_y)
                if square_x > 0 and self._cell_right_diag_span > 0 and not self._board_controller.is_flat():
                    self._render_board_right_diagonal(square_x, square_y, square_corner_x, square_corner_y)
                for x in range(0, model.get_size_x()):
                    for y in range(0, model.get_size_y()):
                        value_x_y_z_t: int = model.get_cell(x, y, square_x, square_y)
                        screen_position_x = square_corner_x + x * (self._cell_size + 1)
                        screen_position_y = square_corner_y + y * (self._cell_size + 1)
                        self._render_cell_value(screen_position_x + 1, screen_position_y + 1, value_x_y_z_t, x, y, square_x, square_y)

    @staticmethod
    def _grid_char(
        lx: int,
        ly: int,
        square_w: int,
        square_h: int,
        step_x: int,
        step_y: int,
    ) -> str:
        """Return the box-drawing character or space for a cell inside a square."""
        is_h_border = (ly % step_y == 0)
        is_v_border = (lx % step_x == 0)
        if not is_h_border and not is_v_border:
            return ' '
        if is_h_border and not is_v_border:
            return '─'
        if not is_h_border and is_v_border:
            return '│'
        row_pos = 0 if ly == 0 else (2 if ly == square_h - 1 else 1)
        col_pos = 0 if lx == 0 else (2 if lx == square_w - 1 else 1)
        return (
            ('╭', '┬', '╮'),
            ('├', '┼', '┤'),
            ('╰', '┴', '╯'),
        )[row_pos][col_pos]

    def _render_board_square(
        self,
        square_i: int,
        square_j: int,
        corner_on_screen_x: int,
        corner_on_screen_y: int,
    ) -> None:
        step_x = self._cell_size + 1
        step_y = self._cell_size + 1
        square_w = self._square_size()
        square_h = self._square_height()
        screen_w = self._screen.get_width()
        screen_h = self._screen.get_height()

        for ly in range(square_h):
            sy = corner_on_screen_y + ly
            if not (0 <= sy < screen_h):
                continue
            for lx in range(square_w):
                sx = corner_on_screen_x + lx
                if not (0 <= sx < screen_w):
                    continue
                ch = self._grid_char(lx, ly, square_w, square_h, step_x, step_y)
                self._screen.set_cell(sx, sy, ch, TextColor.BLACK, TextColor.WHITE)


    def _render_board_left_diagonal(self, square_x: int, square_y: int, square_corner_x: int, square_corner_y: int):
        for i in range(1, self._cell_left_diag_span + self._square_size()):
            diag_x = square_corner_x + i
            diag_y = square_corner_y - i
            self._screen.set_cell(diag_x, diag_y, '/', TextColor.BLACK, TextColor.GRAY)

        for i in range(1, self._cell_left_diag_span + self._square_size()):
            diag_x = square_corner_x + self._square_size() + i 
            diag_y = square_corner_y + self._square_size() - i - 1
            self._screen.set_cell(diag_x, diag_y, '/', TextColor.BLACK, TextColor.GRAY)

        for i in range(0, self._cell_left_diag_span):
            diag_x = square_corner_x + self._square_size() + i + 1
            diag_y = square_corner_y - i - 1
            self._screen.set_cell(diag_x, diag_y, '/', TextColor.BLACK, TextColor.GRAY)


    def _render_board_right_diagonal(self, square_x: int, square_y: int, square_corner_x: int, square_corner_y: int):
        for i in range(1, self._cell_right_diag_span + self._square_size()):
            diag_x = square_corner_x - i - 1
            diag_y = square_corner_y + self._square_size() - i - 1
            self._screen.set_cell(diag_x, diag_y, '\\', TextColor.BLACK, TextColor.GRAY)

        for i in range(1, self._cell_right_diag_span + self._square_size()):
            diag_x = square_corner_x + self._square_size() - i 
            diag_y = square_corner_y - i
            self._screen.set_cell(diag_x, diag_y, '\\', TextColor.BLACK, TextColor.GRAY)

        for i in range(0, self._cell_right_diag_span):
            diag_x = square_corner_x - i - 1
            diag_y = square_corner_y - i - 1
            self._screen.set_cell(diag_x, diag_y, '\\', TextColor.BLACK, TextColor.GRAY)

    def _is_flat(self)->bool:
        return self._board_controller.is_flat()

    def _get_square_corner(self, square_x, square_y):
        corner00x, corner00y = self._get_corner_00()
        square_w = self._square_size()
        square_h = self._square_height()
        square_corner_x = corner00x
        square_corner_y = corner00y

        left_diag_span = self._cell_left_diag_span if not self._is_flat() else 0
        right_diag_span = self._cell_right_diag_span if not self._is_flat() else 0
        if (self._cell_left_diag_span or self._cell_right_diag_span) and not self._is_flat():
            square_corner_x += square_x * (square_w + right_diag_span) - square_y * (square_w + left_diag_span)
            square_corner_y += square_y * (left_diag_span + square_h) + square_x * (right_diag_span + square_h)
        else:
            square_corner_x += square_x * (square_w + 1)
            square_corner_y += square_y * (square_h + 1)
        return (square_corner_x + self._shift_x, square_corner_y + self._shift_y)

    def print_on_screen(self, x, y, bg, fg, text):
        for i in range(0, len(text)):
            self._screen.set_cell(x + i, y, text[i], bg, fg)

    def _render_cell_value(self, screen_x: int, screen_y: int, value: int, x: int, y: int, z: int, t: int)->None:
        # to be implemented in subclasses
        pass

    def _render_instructions(self, is_flat: bool)->None:
        # to be implemented in subclasses
        pass

    def is_4d(self)->bool:
        return self.get_board_model().get_size_t() > 1 and self.get_board_model().get_size_z() > 1
