from typing import Optional
import random

from tesseract.board_model import BoardModel
from tesseract.board_controller import BoardController
from tesseract.board_view import BoardView, VirtualTextualScreen
from tesseract.tui.terminal.terminal_control import TerminalControl
from tesseract.tui.terminal.terminal_screen import TerminalScreenRenderer
from tesseract.tui.keyboard_control import KeyboardControl
from tesseract.board_command import BoardCommand
from tesseract.textual_color import TextualColor
from tesseract.board_status import BoardStatus
from tesseract.puzzle15.puzzle15_board_model import Puzzle15BoardModel

class Pilot15Model(BoardModel):
    DEFAULT_NUMBER_OF_SHUFFLE_MOVES = 5

    def __init__(self):
        super().__init__(2, 2, 2, 2)
        self._number_of_shuffle_moves = self.DEFAULT_NUMBER_OF_SHUFFLE_MOVES
        self._set_initial_array_values()

    def _initial_value(self, x: int, y: int, z: int, t: int) -> int:
        return t * 8 + z * 4 + y * 2 + x + 1

    def _set_initial_array_values(self)->None:
        for x in range(0, 2):
            for y in range(0, 2):
                for z in range(0, 2):
                    for t in range(0, 2):
                        value = self._initial_value(x, y, z, t)
                        self.set_cell(x, y, z, t, value)
        self._empty_cell_position = 15


    def is_solved(self) -> bool:
        for x in range(0, 2):
            for y in range(0, 2):
                for z in range(0, 2):
                    for t in range(0, 2):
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

class Pilot15Controller(BoardController):
    def __init__(self):
        super().__init__(Puzzle15BoardModel())
        self._to_flip = False

    def should_flip_command(self)->bool:
        return self._to_flip

    def reverse_controls(self)->None:
        self._to_flip = not self._to_flip

    def flip_command(board_cmd: BoardCommand)->BoardCommand:
        if board_cmd == BoardCommand.MOVE_UP:
            return BoardCommand.MOVE_DOWN
        elif board_cmd == BoardCommand.MOVE_DOWN:
            return BoardCommand.MOVE_UP
        elif board_cmd == BoardCommand.MOVE_LEFT:
            return BoardCommand.MOVE_RIGHT
        elif board_cmd == BoardCommand.MOVE_RIGHT:
            return BoardCommand.MOVE_LEFT
        elif board_cmd == BoardCommand.MOVE_UPSQ:
            return BoardCommand.MOVE_DOWNSQ
        elif board_cmd == BoardCommand.MOVE_DOWNSQ:
            return BoardCommand.MOVE_UPSQ
        elif board_cmd == BoardCommand.MOVE_LEFTSQ:
            return BoardCommand.MOVE_RIGHTSQ
        elif board_cmd == BoardCommand.MOVE_RIGHTSQ:
            return BoardCommand.MOVE_LEFTSQ
        else:
            return board_cmd
        
    def is_legal(self, board_cmd: BoardCommand)->bool:
        if board_cmd in [BoardCommand.NOP,
                         BoardCommand.SHUFFLE,
                         BoardCommand.ORDER,
                         BoardCommand.REVERSE_CONTROLS,
                         BoardCommand.FLAT_VIEW,
                         BoardCommand.INCREASE_SHUFFLE,
                         BoardCommand.DECREASE_SHUFFLE
                         ]:
            return True
        if board_cmd in [BoardCommand.MOVE_UP,
                         BoardCommand.MOVE_DOWN,
                         BoardCommand.MOVE_LEFT,
                         BoardCommand.MOVE_RIGHT,
                         BoardCommand.MOVE_UPSQ,
                         BoardCommand.MOVE_DOWNSQ,
                         BoardCommand.MOVE_LEFTSQ,
                         BoardCommand.MOVE_RIGHTSQ
                         ]:
            if self.should_flip_command():
                board_cmd = self.flip_command(board_cmd)
            return self._board_model.allowed_move(board_cmd)
        
        return False
        
    def _apply_command(self, board_cmd: BoardCommand)->bool:
        if board_cmd == BoardCommand.NOP:
            return False
        if board_cmd == BoardCommand.REVERSE_CONTROLS:
            self.reverse_controls()
            return False
        if board_cmd in [BoardCommand.MOVE_UP,
                         BoardCommand.MOVE_DOWN,
                         BoardCommand.MOVE_LEFT,
                         BoardCommand.MOVE_RIGHT,
                         BoardCommand.MOVE_UPSQ,
                         BoardCommand.MOVE_DOWNSQ,
                         BoardCommand.MOVE_LEFTSQ,
                         BoardCommand.MOVE_RIGHTSQ
                         ]:
            if self.should_flip_command():
                reverse_board_cmd = self.flip_command(board_cmd)
                if not self.is_legal(reverse_board_cmd):
                    self._report_illegal_command(reverse_board_cmd)
                    return True
                board_cmd = reverse_board_cmd
            self._board_model.move(board_cmd)
            return True
        if board_cmd == BoardCommand.SHUFFLE:
            self._board_model.shuffle()
            return True

        if board_cmd == BoardCommand.ORDER:
            self._board_model.order()
            return True

        if board_cmd == BoardCommand.INCREASE_SHUFFLE:
            self._board_model.increase_shuffle_moves()
            return True

        if board_cmd == BoardCommand.DECREASE_SHUFFLE:
            self._board_model.decrease_shuffle_moves()
            return True

        if board_cmd == BoardCommand.FLAT_VIEW:
            return False

        return False

class Pilot15View(BoardView):
    def __init__(
        self,
        board_controller: Optional[BoardController] = None,
        virtual_screen: Optional[VirtualTextualScreen] = None,
    ):
        controller = board_controller if board_controller is not None else Pilot15Controller()
        screen = virtual_screen if virtual_screen is not None else VirtualTextualScreen(40, 80)
        super().__init__(controller, screen, 8, 5, 3)

    def _instructions_printout(self):
        self.print_on_screen(1, 1, TextualColor.BLACK, TextualColor.GREEN, "Use arrow keys")
        self.print_on_screen(1, 2, TextualColor.BLACK, TextualColor.GREEN, "to move the pieces")
        self.print_on_screen(1, 3, TextualColor.BLACK, TextualColor.GREEN, "inside the square")

        self.print_on_screen(1, 5, TextualColor.BLACK, TextualColor.GREEN, "Use WASD keys")
        self.print_on_screen(1, 6, TextualColor.BLACK, TextualColor.GREEN, "to move the pieces")
        self.print_on_screen(1, 7, TextualColor.BLACK, TextualColor.GREEN, "from square")
        self.print_on_screen(1, 8, TextualColor.BLACK, TextualColor.GREEN, "to square")

        self.print_on_screen(1, 10, TextualColor.BLACK, TextualColor.GREEN, "Directions:")

        self.print_on_screen(1, 12,  TextualColor.BLACK, TextualColor.GREEN, "A    W")
        self.print_on_screen(1, 13, TextualColor.BLACK, TextualColor.GREEN, " \\  /")
        self.print_on_screen(1, 14, TextualColor.BLACK, TextualColor.GREEN, "  \\/")
        self.print_on_screen(1, 15, TextualColor.BLACK, TextualColor.GREEN, "  /\\")
        self.print_on_screen(1, 16, TextualColor.BLACK, TextualColor.GREEN, " /  \\")
        self.print_on_screen(1, 17, TextualColor.BLACK, TextualColor.GREEN, "S    D")

        self.print_on_screen(50, 0, TextualColor.BLACK, TextualColor.GREEN, "Press Enter or Space")
        self.print_on_screen(50, 1, TextualColor.BLACK, TextualColor.GREEN, "to shuffle")
        self.print_on_screen(50, 3, TextualColor.BLACK, TextualColor.GREEN, "Press O to restore the order")
        self.print_on_screen(50, 5, TextualColor.BLACK, TextualColor.GREEN, "Press R to reverse controls")
        self.print_on_screen(50, 6, TextualColor.BLACK, TextualColor.GREEN, "and move the empty cell")

        self.print_on_screen(60, 53, TextualColor.BLACK, TextualColor.GREEN, f"Shuffle moves: {self._board_controller._board_model.get_number_of_shuffle_moves()}")
        
        self.print_on_screen(60, 55, TextualColor.BLACK, TextualColor.GREEN, "Correct order is:")

        self.print_on_screen(60, 58, TextualColor.BLACK, TextualColor.GREEN, " 1  2     5  6")
        self.print_on_screen(60, 59, TextualColor.BLACK, TextualColor.GREEN, " 3  4     7  8")

        self.print_on_screen(60, 62, TextualColor.BLACK, TextualColor.GREEN, " 9 10    11 12")
        self.print_on_screen(60, 63, TextualColor.BLACK, TextualColor.GREEN, "13 14    15")


    def _render_digit(self, x: int, y: int, value: int, bg: TextualColor, fg: TextualColor):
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

    def _render_cell_value(self, x: int, y: int, value: int):
        fg = TextualColor.WHITE
        bg = TextualColor.BLACK
        if value > 9 and value != 16:
            self._render_digit(x - 1, y + 1, 1, bg, fg)
            self._render_digit(x + 4, y + 1, value - 10, bg, fg)
        elif value <= 9:
            self._render_digit(x + 2, y + 1, value, bg, fg)

    def _draw_1(self, x: int, y: int, bg: TextualColor = TextualColor.BLACK, fg: TextualColor = TextualColor.WHITE):
        self.render_screen_cell(x+2, y, 1, bg, fg)
        self.render_screen_cell(x+2, y+1, 1, bg, fg)
        self.render_screen_cell(x+2, y+2, 1, bg, fg)
        self.render_screen_cell(x+2, y+3, 1, bg, fg)
        self.render_screen_cell(x+2, y+4, 1, bg, fg)

    def _draw_2(self, x: int, y: int, bg: TextualColor = TextualColor.BLACK, fg: TextualColor = TextualColor.WHITE):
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

    def _draw_3(self, x: int, y: int, bg: TextualColor = TextualColor.BLACK, fg: TextualColor = TextualColor.WHITE):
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

    def _draw_4(self, x: int, y: int, bg: TextualColor = TextualColor.BLACK, fg: TextualColor = TextualColor.WHITE):
        self.render_screen_cell(x, y, 4, bg, fg)
        self.render_screen_cell(x, y+1, 4, bg, fg)
        self.render_screen_cell(x, y+2, 4, bg, fg)
        self.render_screen_cell(x+1, y+2, 4, bg, fg)
        self.render_screen_cell(x+2, y+2, 4, bg, fg)
        self.render_screen_cell(x+2, y, 4, bg, fg)
        self.render_screen_cell(x+2, y+1, 4, bg, fg)
        self.render_screen_cell(x+2, y+3, 4, bg, fg)
        self.render_screen_cell(x+2, y+4, 4, bg, fg)

    def _draw_5(self, x: int, y: int, bg: TextualColor = TextualColor.BLACK, fg: TextualColor = TextualColor.WHITE):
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

    def _draw_6(self, x: int, y: int, bg: TextualColor = TextualColor.BLACK, fg: TextualColor = TextualColor.WHITE):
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

    def _draw_7(self, x: int, y: int, bg: TextualColor = TextualColor.BLACK, fg: TextualColor = TextualColor.WHITE):
        self.render_screen_cell(x, y, 7, bg, fg)
        self.render_screen_cell(x+1, y, 7, bg, fg)
        self.render_screen_cell(x+2, y, 7, bg, fg)
        self.render_screen_cell(x+2, y+1, 7, bg, fg)
        self.render_screen_cell(x+2, y+2, 7, bg, fg)
        self.render_screen_cell(x+2, y+3, 7, bg, fg)
        self.render_screen_cell(x+2, y+4, 7, bg, fg)

    def _draw_8(self, x: int, y: int, bg: TextualColor = TextualColor.BLACK, fg: TextualColor = TextualColor.WHITE):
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

    def _draw_9(self, x: int, y: int, bg: TextualColor = TextualColor.BLACK, fg: TextualColor = TextualColor.WHITE):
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

    def _draw_0(self, x: int, y: int, bg: TextualColor = TextualColor.BLACK, fg: TextualColor = TextualColor.WHITE):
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

    def render_screen_cell(self, x: int, y: int, value: int,bg: TextualColor, fg: TextualColor) -> None:
        raise NotImplementedError("render_screen_cell must be implemented in a subclass of Pilot15View")

class Pilot15ViewBlocks(Pilot15View):
    def render_screen_cell(self, x: int, y: int, value: int,bg: TextualColor, fg: TextualColor) -> None:
        self._screen.set_cell(x, y, '#', bg, fg)


class Pilot15ViewDigits(Pilot15View):
    def _render_cell_value(self, x: int, y: int, value: int):
        self._screen.set_cell(x, y, str(value), TextualColor.WHITE, TextualColor.BLACK)

def main():
    controller = Pilot15Controller()
    screen = VirtualTextualScreen(67, 80)
    terminal_renderer = TerminalScreenRenderer(screen)
    view = Pilot15ViewBlocks(controller, screen)
    view.render()
    
    keyboard_control = KeyboardControl()
    while True:
        cmd = keyboard_control.get_next_command_from_input()
        if cmd != BoardCommand.NOP:
            controller.process_command(cmd)
    
if __name__ == "__main__":
    main()
