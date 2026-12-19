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
            fg = TextColor.ORANGE
            symbol = "%"
        elif value == SnakeCell.TAIL.value:
            fg = TextColor.ORANGE
            symbol = "#"
        elif value == SnakeCell.FOOD.value:
            fg = TextColor.YELLOW
            symbol = "@"
        self._screen.set_cell(screen_x, screen_y, symbol, bg, fg)

    def _render_instructions(self, is_flat):
        if self.is_4d():
            self.print_on_screen(1,  5, TextColor.BLACK, TextColor.GREEN, "Use WASD keys")
            self.print_on_screen(1,  6, TextColor.BLACK, TextColor.GREEN, "to move the pieces")
            self.print_on_screen(1,  7, TextColor.BLACK, TextColor.GREEN, "from square")
            self.print_on_screen(1,  8, TextColor.BLACK, TextColor.GREEN, "to square")

            if is_flat:
                self.print_on_screen(1, 12, TextColor.BLACK, TextColor.GREEN, "     W     ")
                self.print_on_screen(1, 13, TextColor.BLACK, TextColor.GREEN, "           ")
                self.print_on_screen(1, 14, TextColor.BLACK, TextColor.GREEN, " A       D ")
                self.print_on_screen(1, 15, TextColor.BLACK, TextColor.GREEN, "           ")
                self.print_on_screen(1, 16, TextColor.BLACK, TextColor.GREEN, "     S     ")
            else:
                self.print_on_screen(1, 12, TextColor.BLACK, TextColor.GREEN, "A    W     ")
                self.print_on_screen(1, 13, TextColor.BLACK, TextColor.GREEN, " \\  /       ")
                self.print_on_screen(1, 14, TextColor.BLACK, TextColor.GREEN, "  \\/        ")
                self.print_on_screen(1, 15, TextColor.BLACK, TextColor.GREEN, "  /\\        ")
                self.print_on_screen(1, 16, TextColor.BLACK, TextColor.GREEN, " /  \\       ")
                self.print_on_screen(1, 17, TextColor.BLACK, TextColor.GREEN, "S    D     ")


    def _render_speed_and_score(self):
        score_string = f"SCORE {self.get_board_model().get_score():05d}"
        self.print_on_screen(60, 1, TextColor.BLACK, TextColor.CYAN, score_string)

        speed_string = f"SPEED    {self.get_board_model().get_speed():02d}"
        self.print_on_screen(60, 3, TextColor.BLACK, TextColor.CYAN, speed_string)

    
