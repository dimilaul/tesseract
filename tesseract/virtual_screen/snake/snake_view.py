# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Dimi Laul

from tesseract.snake.snake_cell import SnakeCell
from tesseract.virtual_screen.text_color import TextColor
from tesseract.virtual_screen.virtual_screen_board_view import VirtualScreenBoardView


class SnakeView(VirtualScreenBoardView):
    def __init__(
        self,
        board_controller,
        virtual_screen,
        cell_size=1,
        cell_left_diag_span=2,
        cell_right_diag_span=1,
    ):
        super().__init__(
            board_controller,
            virtual_screen,
            cell_size,
            cell_left_diag_span,
            cell_right_diag_span,
        )
        if self.get_board_model().get_size_t() == 1:
            self._shift_y = 10
        if self.get_board_model().get_size_z() == 1:
            self._shift_x = 10

    def _render_cell_value(
        self,
        screen_x,
        screen_y,
        value,
        x,
        y,
        z,
        t,
    ):
        bg: TextColor = TextColor.BLACK
        fg: TextColor = TextColor.WHITE
        symbol: str = " "
        if value == SnakeCell.HEAD.value:
            fg = TextColor.YELLOW
            symbol = "%"
        elif value == SnakeCell.TAIL.value:
            fg = TextColor.ORANGE
            symbol = "#"
        elif value == SnakeCell.FOOD.value:
            fg = TextColor.GREEN
            symbol = "@"
        self._screen.set_cell(screen_x, screen_y, symbol, bg, fg)

    def _render_instructions(self, is_flat):
        if is_flat:
            pass
        else:
            pass

    def _render_score(self):
        pass

    
