# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Dimi Laul

from tesseract.puzzle15.puzzle15_board_controller import Puzzle15BoardController
from tesseract.virtual_screen.virtual_screen_board_view import VirtualScreenBoardView
from tesseract.virtual_screen.virtual_textual_screen import VirtualTextualScreen
from tesseract.virtual_screen.text_color import TextColor

class Puzzle15View(VirtualScreenBoardView):
    def __init__(
        self,
        board_controller: Puzzle15BoardController,
        virtual_screen: VirtualTextualScreen = None,
    ):
        super().__init__(board_controller, virtual_screen, 8, 5, 3)
        if not self.is_4d():
            self._shift_x = 13

    def is_4d(self)->bool:
        return self.get_board_model().get_size_t() > 1 and self.get_board_model().get_size_z() > 1

    def _instructions_printout(self, is_flat=False):
        self.print_on_screen(1,  1, TextColor.BLACK, TextColor.GREEN, "Use arrow keys.         ")
        self.print_on_screen(1,  2, TextColor.BLACK, TextColor.GREEN, "to move the pieces     ")
        self.print_on_screen(1,  3, TextColor.BLACK, TextColor.GREEN, "inside the square     ")

        if self.is_4d():
            self.print_on_screen(1,  4, TextColor.BLACK, TextColor.GREEN, "                     ")
            self.print_on_screen(1,  5, TextColor.BLACK, TextColor.GREEN, "Use WASD keys.      ")
            self.print_on_screen(1,  6, TextColor.BLACK, TextColor.GREEN, "to move the pieces ")
            self.print_on_screen(1,  7, TextColor.BLACK, TextColor.GREEN, "from square       ")
            self.print_on_screen(1,  8, TextColor.BLACK, TextColor.GREEN, "to square.       ")
            self.print_on_screen(1,  9, TextColor.BLACK, TextColor.GREEN, "                ")
            self.print_on_screen(1, 10, TextColor.BLACK, TextColor.GREEN, "Directions:    ")
            self.print_on_screen(1, 11, TextColor.BLACK, TextColor.GREEN, "              ")

            if is_flat:
                self.print_on_screen(1, 12, TextColor.BLACK, TextColor.GREEN, "     W                  ")
                self.print_on_screen(1, 13, TextColor.BLACK, TextColor.GREEN, "                        ")
                self.print_on_screen(1, 14, TextColor.BLACK, TextColor.GREEN, " A       S              ")
                self.print_on_screen(1, 15, TextColor.BLACK, TextColor.GREEN, "                        ")
                self.print_on_screen(1, 16, TextColor.BLACK, TextColor.GREEN, "     D                  ")
                self.print_on_screen(1, 17, TextColor.BLACK, TextColor.GREEN, "                        ")

            else:
                self.print_on_screen(1, 12, TextColor.BLACK, TextColor.GREEN, "A    W       ")
                self.print_on_screen(1, 13, TextColor.BLACK, TextColor.GREEN, " \\  /       ")
                self.print_on_screen(1, 14, TextColor.BLACK, TextColor.GREEN, "  \\/       ")
                self.print_on_screen(1, 15, TextColor.BLACK, TextColor.GREEN, "  /\\      ")
                self.print_on_screen(1, 16, TextColor.BLACK, TextColor.GREEN, " /  \\    ")
                self.print_on_screen(1, 17, TextColor.BLACK, TextColor.GREEN, "S    D  ")

        if is_flat:
            self.print_on_screen(24,  2, TextColor.BLACK, TextColor.GREEN, " ")
            self.print_on_screen(23,  3, TextColor.BLACK, TextColor.GREEN, "  ")
            if self.is_4d():
                self.print_on_screen(22,  4, TextColor.BLACK, TextColor.GREEN, "   ")
                self.print_on_screen(21,  5, TextColor.BLACK, TextColor.GREEN, "    ")
                self.print_on_screen(20,  6, TextColor.BLACK, TextColor.GREEN, "     ")
                self.print_on_screen(19,  7, TextColor.BLACK, TextColor.GREEN, "      ")
                self.print_on_screen(18,  8, TextColor.BLACK, TextColor.GREEN, "       ")
                self.print_on_screen(17,  9, TextColor.BLACK, TextColor.GREEN, "        ")
                self.print_on_screen(16, 10, TextColor.BLACK, TextColor.GREEN, "         ")
                self.print_on_screen(15, 11, TextColor.BLACK, TextColor.GREEN, "          ")

        if not is_flat:        
            self.print_on_screen(51, 0, TextColor.BLACK, TextColor.GREEN, "Press Enter or Space        ")
            self.print_on_screen(51, 1, TextColor.BLACK, TextColor.GREEN, "to shuffle                  ")
            self.print_on_screen(51, 2, TextColor.BLACK, TextColor.GREEN, "                            ")
            self.print_on_screen(51, 3, TextColor.BLACK, TextColor.GREEN, "Press O to restore the order")
            self.print_on_screen(51, 4, TextColor.BLACK, TextColor.GREEN, "                            ")
            self.print_on_screen(51, 5, TextColor.BLACK, TextColor.GREEN, "Press R to reverse controls ")
            self.print_on_screen(51, 6, TextColor.BLACK, TextColor.GREEN, "from filled to empty cell   ")
        else:
            self.print_on_screen(1, 50, TextColor.BLACK, TextColor.GREEN, "Press Enter or Space        ")
            self.print_on_screen(1, 51, TextColor.BLACK, TextColor.GREEN, "to shuffle                  ")
            self.print_on_screen(1, 52, TextColor.BLACK, TextColor.GREEN, "                            ")
            self.print_on_screen(1, 53, TextColor.BLACK, TextColor.GREEN, "Press O to restore the order")
            self.print_on_screen(1, 54, TextColor.BLACK, TextColor.GREEN, "                            ")
            self.print_on_screen(1, 55, TextColor.BLACK, TextColor.GREEN, "Press R to reverse controls ")
            self.print_on_screen(1, 56, TextColor.BLACK, TextColor.GREEN, "from filled to empty cell   ")


        self.print_on_screen(60, 50, TextColor.BLACK, TextColor.WHITE, "Cells next to the   ")
        self.print_on_screen(60, 51, TextColor.BLACK, TextColor.WHITE, "empty one is  ")
        self.print_on_screen(73, 51, TextColor.CYAN, TextColor.WHITE, "cyan")
        self.print_on_screen(77, 51, TextColor.BLACK, TextColor.WHITE, "   ")
        self.print_on_screen(60, 52, TextColor.BLACK, TextColor.WHITE, "                    ")        
        self.print_on_screen(60, 53, TextColor.BLACK, TextColor.GREEN, f"Shuffle moves: {self._board_controller._board_model.get_number_of_shuffle_moves():3}  ")
        self.print_on_screen(60, 54, TextColor.BLACK, TextColor.GREEN, "                    ")    

        if self.is_4d():    
            self.print_on_screen(60, 55, TextColor.GREEN, TextColor.WHITE, "The correct order is")
            self.print_on_screen(60, 56, TextColor.GREEN, TextColor.WHITE, "                    ")
            self.print_on_screen(60, 57, TextColor.GREEN, TextColor.WHITE, "                    ")
            self.print_on_screen(60, 58, TextColor.GREEN, TextColor.WHITE, "  1  2              ")
            self.print_on_screen(60, 59, TextColor.GREEN, TextColor.WHITE, "  3  4    5  6      ")
            self.print_on_screen(60, 60, TextColor.GREEN, TextColor.WHITE, "          7  8      ")
            self.print_on_screen(60, 61, TextColor.GREEN, TextColor.WHITE, " 9 10               ")
            self.print_on_screen(60, 62, TextColor.GREEN, TextColor.WHITE, "11 12   13 14       ")
            self.print_on_screen(60, 63, TextColor.GREEN, TextColor.WHITE, "        15          ")


    def _render_digit(self, x: int, y: int, value: int, bg: TextColor, fg: TextColor):
        if value == 1:
            self._draw_1(x, y, bg, fg)
        elif value == 2:
            self._draw_2(x, y, bg, fg)
        elif value == 3:
            self._draw_3(x, y, bg, fg)
        elif value == 4:
            self._draw_4(x, y, bg, fg)
        elif value == 5:
            self._draw_5(x, y, bg, fg)
        elif value == 6:
            self._draw_6(x, y, bg, fg)
        elif value == 7:
            self._draw_7(x, y, bg, fg)
        elif value == 8:
            self._draw_8(x, y, bg, fg)
        elif value == 9:
            self._draw_9(x, y, bg, fg)
        elif value == 0:
            self._draw_0(x, y, bg, fg)

    def _render_cell_value(self, screen_x: int, screen_y: int, value: int, x: int, y: int, z: int, t: int)->None:
        fg = TextColor.WHITE
        bg = TextColor.BLACK
        if self._board_controller.get_board_model().is_neighbour_to_empty_cell(x, y, z, t):
            bg = TextColor.CYAN
        if value > 9 and value != 16:
            self._render_digit(screen_x - 1, screen_y + 1, 1, bg, fg)
            self._render_digit(screen_x + 4, screen_y + 1, value - 10, bg, fg)
        elif value <= 9:
            self._render_digit(screen_x + 2, screen_y + 1, value, bg, fg)

    def _draw_1(self, x: int, y: int, bg: TextColor = TextColor.BLACK, fg: TextColor = TextColor.WHITE):
        self.render_screen_cell(x+2, y, 1, bg, fg)
        self.render_screen_cell(x+2, y+1, 1, bg, fg)
        self.render_screen_cell(x+2, y+2, 1, bg, fg)
        self.render_screen_cell(x+2, y+3, 1, bg, fg)
        self.render_screen_cell(x+2, y+4, 1, bg, fg)

    def _draw_2(self, x: int, y: int, bg: TextColor = TextColor.BLACK, fg: TextColor = TextColor.WHITE):
        self.render_screen_cell(x, y, 2, bg, fg)
        self.render_screen_cell(x+1, y, 2, bg, fg)
        self.render_screen_cell(x+2, y, 2, bg, fg)
        self.render_screen_cell(x+2, y+1, 2, bg, fg)
        self.render_screen_cell(x+2, y+2, 2, bg, fg)
        self.render_screen_cell(x+1, y+2, 2, bg, fg)
        self.render_screen_cell(x, y+2, 2, bg, fg)
        self.render_screen_cell(x, y+3, 2, bg, fg)
        self.render_screen_cell(x, y+4, 2, bg, fg)
        self.render_screen_cell(x+1, y+4, 2, bg, fg)
        self.render_screen_cell(x+2, y+4, 2, bg, fg)

    def _draw_3(self, x: int, y: int, bg: TextColor = TextColor.BLACK, fg: TextColor = TextColor.WHITE):
        self.render_screen_cell(x, y, 3, bg, fg)
        self.render_screen_cell(x+1, y, 3, bg, fg)
        self.render_screen_cell(x+2, y, 3, bg, fg)
        self.render_screen_cell(x+2, y+1, 3, bg, fg)
        self.render_screen_cell(x+2, y+2, 3, bg, fg)
        self.render_screen_cell(x+1, y+2, 3, bg, fg)
        self.render_screen_cell(x, y+2, 3, bg, fg)
        self.render_screen_cell(x+2, y+3, 3, bg, fg)
        self.render_screen_cell(x+2, y+4, 3, bg, fg)
        self.render_screen_cell(x+1, y+4, 3, bg, fg)
        self.render_screen_cell(x, y+4, 3, bg, fg)

    def _draw_4(self, x: int, y: int, bg: TextColor = TextColor.BLACK, fg: TextColor = TextColor.WHITE):
        self.render_screen_cell(x, y, 4, bg, fg)
        self.render_screen_cell(x, y+1, 4, bg, fg)
        self.render_screen_cell(x, y+2, 4, bg, fg)
        self.render_screen_cell(x+1, y+2, 4, bg, fg)
        self.render_screen_cell(x+2, y+2, 4, bg, fg)
        self.render_screen_cell(x+2, y, 4, bg, fg)
        self.render_screen_cell(x+2, y+1, 4, bg, fg)
        self.render_screen_cell(x+2, y+3, 4, bg, fg)
        self.render_screen_cell(x+2, y+4, 4, bg, fg)

    def _draw_5(self, x: int, y: int, bg: TextColor = TextColor.BLACK, fg: TextColor = TextColor.WHITE):
        self.render_screen_cell(x, y, 5, bg, fg)
        self.render_screen_cell(x+1, y, 5, bg, fg)
        self.render_screen_cell(x+2, y, 5, bg, fg)
        self.render_screen_cell(x, y+1, 5, bg, fg)
        self.render_screen_cell(x, y+2, 5, bg, fg)
        self.render_screen_cell(x+1, y+2, 5, bg, fg)
        self.render_screen_cell(x+2, y+2, 5, bg, fg)
        self.render_screen_cell(x+2, y+3, 5, bg, fg)
        self.render_screen_cell(x+2, y+4, 5, bg, fg)
        self.render_screen_cell(x+1, y+4, 5, bg, fg)
        self.render_screen_cell(x, y+4, 5, bg, fg)

    def _draw_6(self, x: int, y: int, bg: TextColor = TextColor.BLACK, fg: TextColor = TextColor.WHITE):
        self.render_screen_cell(x, y, 6, bg, fg)
        self.render_screen_cell(x+1, y, 6, bg, fg)
        self.render_screen_cell(x+2, y, 6, bg, fg)
        self.render_screen_cell(x, y+1, 6, bg, fg)
        self.render_screen_cell(x, y+2, 6, bg, fg)
        self.render_screen_cell(x+1, y+2, 6, bg, fg)
        self.render_screen_cell(x+2, y+2, 6, bg, fg)
        self.render_screen_cell(x+2, y+3, 6, bg, fg)
        self.render_screen_cell(x+2, y+4, 6, bg, fg)
        self.render_screen_cell(x+1, y+4, 6, bg, fg)
        self.render_screen_cell(x, y+4, 6, bg, fg)
        self.render_screen_cell(x, y+3, 6, bg, fg)

    def _draw_7(self, x: int, y: int, bg: TextColor = TextColor.BLACK, fg: TextColor = TextColor.WHITE):
        self.render_screen_cell(x, y, 7, bg, fg)
        self.render_screen_cell(x+1, y, 7, bg, fg)
        self.render_screen_cell(x+2, y, 7, bg, fg)
        self.render_screen_cell(x+2, y+1, 7, bg, fg)
        self.render_screen_cell(x+2, y+2, 7, bg, fg)
        self.render_screen_cell(x+2, y+3, 7, bg, fg)
        self.render_screen_cell(x+2, y+4, 7, bg, fg)

    def _draw_8(self, x: int, y: int, bg: TextColor = TextColor.BLACK, fg: TextColor = TextColor.WHITE):
        self.render_screen_cell(x, y, 8, bg, fg)
        self.render_screen_cell(x+1, y, 8, bg, fg)
        self.render_screen_cell(x+2, y, 8, bg, fg)
        self.render_screen_cell(x, y+1, 8, bg, fg)
        self.render_screen_cell(x+2, y+1, 8, bg, fg)
        self.render_screen_cell(x, y+2, 8, bg, fg)
        self.render_screen_cell(x+1, y+2, 8, bg, fg)
        self.render_screen_cell(x+2, y+2, 8, bg, fg)
        self.render_screen_cell(x, y+3, 8, bg, fg)
        self.render_screen_cell(x+2, y+3, 8, bg, fg)
        self.render_screen_cell(x, y+4, 8, bg, fg)
        self.render_screen_cell(x+1, y+4, 8, bg, fg)
        self.render_screen_cell(x+2, y+4, 8, bg, fg)

    def _draw_9(self, x: int, y: int, bg: TextColor = TextColor.BLACK, fg: TextColor = TextColor.WHITE):
        self.render_screen_cell(x, y, 9, bg, fg)
        self.render_screen_cell(x+1, y, 9, bg, fg)
        self.render_screen_cell(x+2, y, 9, bg, fg)
        self.render_screen_cell(x, y+1, 9, bg, fg)
        self.render_screen_cell(x+2, y+1, 9, bg, fg)
        self.render_screen_cell(x, y+2, 9, bg, fg)
        self.render_screen_cell(x+1, y+2, 9, bg, fg)
        self.render_screen_cell(x+2, y+2, 9, bg, fg)
        self.render_screen_cell(x+2, y+3, 9, bg, fg)
        self.render_screen_cell(x+2, y+4, 9, bg, fg)

    def _draw_0(self, x: int, y: int, bg: TextColor = TextColor.BLACK, fg: TextColor = TextColor.WHITE):
        self.render_screen_cell(x, y, 0, bg, fg)
        self.render_screen_cell(x+1, y, 0, bg, fg)
        self.render_screen_cell(x+2, y, 0, bg, fg)
        self.render_screen_cell(x, y+1, 0, bg, fg)
        self.render_screen_cell(x+2, y+1, 0, bg, fg)
        self.render_screen_cell(x, y+2, 0, bg, fg)
        self.render_screen_cell(x+2, y+2, 0, bg, fg)
        self.render_screen_cell(x, y+3, 0, bg, fg)
        self.render_screen_cell(x+2, y+3, 0, bg, fg)
        self.render_screen_cell(x, y+4, 0, bg, fg)
        self.render_screen_cell(x+1, y+4, 0, bg, fg)
        self.render_screen_cell(x+2, y+4, 0, bg, fg)

    def render_screen_cell(self, x: int, y: int, value: int,bg: TextColor, fg: TextColor) -> None:
        raise NotImplementedError("render_screen_cell must be implemented in a subclass of Pilot15View")

class Puzzle15BlocksView(Puzzle15View):
    def render_screen_cell(self, x: int, y: int, value: int,bg: TextColor, fg: TextColor) -> None:
        self._screen.set_cell(x, y, '#', bg, fg)


class Puzzle15DigitsView(Puzzle15View):
    def _render_cell_value(self, x: int, y: int, value: int):
        self._screen.set_cell(x, y, str(value), TextColor.WHITE, TextColor.BLACK)
