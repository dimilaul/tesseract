from typing import Optional

from tesseract.board_model import BoardModel
from tesseract.board_controller import BoardController
from tesseract.board_view import BoardView, VirtualTextualScreen
from tesseract.tui.terminal.terminal_control import TerminalControl
from tesseract.tui.terminal.terminal_screen import TerminalScreenRenderer
from tesseract.tui.keyboard_control import KeyboardControl
from tesseract.board_command import BoardCommand
from tesseract.textual_color import TextualColor

class Pilot15Model(BoardModel):
    def __init__(self):
        super().__init__(2, 2, 2, 2)
        for x in range(0, 2):
            for y in range(0, 2):
                for z in range(0, 2):
                    for t in range(0, 2):
                        value = self._initial_value(x, y, z, t)
                        self.set_cell(x, y, z, t, value)

    def _initial_value(self, x: int, y: int, z: int, t: int) -> int:
        return y * 8 + x * 4 + t * 2 + z + 1

    def verify_if_solved(self) -> bool:
        for x in range(0, 2):
            for y in range(0, 2):
                for z in range(0, 2):
                    for t in range(0, 2):
                        expected_value = self._initial_value(x, y, z, t)
                        if self.get_cell(x, y, z, t) != expected_value:
                            return False
        return True

    def can_move_up(self)->bool:
        return False

    def can_move_down(self)->bool:
        return False
    
    def can_move_left(self)->bool:
        return False
    
    def can_move_right(self)->bool:
        return False

    def move_up(self)->None:
        pass

    def move_down(self)->None:
        pass
        
    def move_left(self)->None:
        pass

    def move_right(self)->None:
        pass
        
class Pilot15Controller(BoardController):
    def __init__(self):
        super().__init__(Pilot15Model())
        
    def is_legal(self, board_cmd: BoardCommand)->bool:
        if board_cmd == BoardCommand.NOP:
            return True
        return False
        
    def _apply_command(self, board_cmd: BoardCommand)->bool:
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
        self._screen.set_cell(x+2, y, '1', bg, fg)
        self._screen.set_cell(x+2, y+1, '1', bg, fg)
        self._screen.set_cell(x+2, y+2, '1', bg, fg)
        self._screen.set_cell(x+2, y+3, '1', bg, fg)
        self._screen.set_cell(x+2, y+4, '1', bg, fg)

    def _draw_2(self, x: int, y: int, bg: TextualColor = TextualColor.BLACK, fg: TextualColor = TextualColor.WHITE):
        self._screen.set_cell(x, y, '2', bg, fg)
        self._screen.set_cell(x+1, y, '2', bg, fg)
        self._screen.set_cell(x+2, y, '2', bg, fg)
        self._screen.set_cell(x+2, y+1, '2', bg, fg)
        self._screen.set_cell(x+2, y+2, '2', bg, fg)
        self._screen.set_cell(x+1, y+2, '2', bg, fg)
        self._screen.set_cell(x, y+2, '2', bg, fg)
        self._screen.set_cell(x, y+3, '2', bg, fg)
        self._screen.set_cell(x, y+4, '2', bg, fg)
        self._screen.set_cell(x+1, y+4, '2', bg, fg)
        self._screen.set_cell(x+2, y+4, '2', bg, fg)

    def _draw_3(self, x: int, y: int, bg: TextualColor = TextualColor.BLACK, fg: TextualColor = TextualColor.WHITE):
        self._screen.set_cell(x, y, '3', bg, fg)
        self._screen.set_cell(x+1, y, '3', bg, fg)
        self._screen.set_cell(x+2, y, '3', bg, fg)
        self._screen.set_cell(x+2, y+1, '3', bg, fg)
        self._screen.set_cell(x+2, y+2, '3', bg, fg)
        self._screen.set_cell(x+1, y+2, '3', bg, fg)
        self._screen.set_cell(x, y+2, '3', bg, fg)
        self._screen.set_cell(x+2, y+3, '3', bg, fg)
        self._screen.set_cell(x+2, y+4, '3', bg, fg)
        self._screen.set_cell(x+1, y+4, '3', bg, fg)
        self._screen.set_cell(x, y+4, '3', bg, fg)

    def _draw_4(self, x: int, y: int, bg: TextualColor = TextualColor.BLACK, fg: TextualColor = TextualColor.WHITE):
        self._screen.set_cell(x, y, '4', bg, fg)
        self._screen.set_cell(x, y+1, '4', bg, fg)
        self._screen.set_cell(x, y+2, '4', bg, fg)
        self._screen.set_cell(x+1, y+2, '4', bg, fg)
        self._screen.set_cell(x+2, y+2, '4', bg, fg)
        self._screen.set_cell(x+2, y, '4', bg, fg)
        self._screen.set_cell(x+2, y+1, '4', bg, fg)
        self._screen.set_cell(x+2, y+3, '4', bg, fg)
        self._screen.set_cell(x+2, y+4, '4', bg, fg)

    def _draw_5(self, x: int, y: int, bg: TextualColor = TextualColor.BLACK, fg: TextualColor = TextualColor.WHITE):
        self._screen.set_cell(x, y, '5', bg, fg)
        self._screen.set_cell(x+1, y, '5', bg, fg)
        self._screen.set_cell(x+2, y, '5', bg, fg)
        self._screen.set_cell(x, y+1, '5', bg, fg)
        self._screen.set_cell(x, y+2, '5', bg, fg)
        self._screen.set_cell(x+1, y+2, '5', bg, fg)
        self._screen.set_cell(x+2, y+2, '5', bg, fg)
        self._screen.set_cell(x+2, y+3, '5', bg, fg)
        self._screen.set_cell(x+2, y+4, '5', bg, fg)
        self._screen.set_cell(x+1, y+4, '5', bg, fg)
        self._screen.set_cell(x, y+4, '5', bg, fg)

    def _draw_6(self, x: int, y: int, bg: TextualColor = TextualColor.BLACK, fg: TextualColor = TextualColor.WHITE):
        self._screen.set_cell(x, y, '6', bg, fg)
        self._screen.set_cell(x+1, y, '6', bg, fg)
        self._screen.set_cell(x+2, y, '6', bg, fg)
        self._screen.set_cell(x, y+1, '6', bg, fg)
        self._screen.set_cell(x, y+2, '6', bg, fg)
        self._screen.set_cell(x+1, y+2, '6', bg, fg)
        self._screen.set_cell(x+2, y+2, '6', bg, fg)
        self._screen.set_cell(x+2, y+3, '6', bg, fg)
        self._screen.set_cell(x+2, y+4, '6', bg, fg)
        self._screen.set_cell(x+1, y+4, '6', bg, fg)
        self._screen.set_cell(x, y+4, '6', bg, fg)
        self._screen.set_cell(x, y+3, '6', bg, fg)

    def _draw_7(self, x: int, y: int, bg: TextualColor = TextualColor.BLACK, fg: TextualColor = TextualColor.WHITE):
        self._screen.set_cell(x, y, '7', bg, fg)
        self._screen.set_cell(x+1, y, '7', bg, fg)
        self._screen.set_cell(x+2, y, '7', bg, fg)
        self._screen.set_cell(x+2, y+1, '7', bg, fg)
        self._screen.set_cell(x+2, y+2, '7', bg, fg)
        self._screen.set_cell(x+2, y+3, '7', bg, fg)
        self._screen.set_cell(x+2, y+4, '7', bg, fg)

    def _draw_8(self, x: int, y: int, bg: TextualColor = TextualColor.BLACK, fg: TextualColor = TextualColor.WHITE):
        self._screen.set_cell(x, y, '8', bg, fg)
        self._screen.set_cell(x+1, y, '8', bg, fg)
        self._screen.set_cell(x+2, y, '8', bg, fg)
        self._screen.set_cell(x, y+1, '8', bg, fg)
        self._screen.set_cell(x+2, y+1, '8', bg, fg)
        self._screen.set_cell(x, y+2, '8', bg, fg)
        self._screen.set_cell(x+1, y+2, '8', bg, fg)
        self._screen.set_cell(x+2, y+2, '8', bg, fg)
        self._screen.set_cell(x, y+3, '8', bg, fg)
        self._screen.set_cell(x+2, y+3, '8', bg, fg)
        self._screen.set_cell(x, y+4, '8', bg, fg)
        self._screen.set_cell(x+1, y+4, '8', bg, fg)
        self._screen.set_cell(x+2, y+4, '8', bg, fg)

    def _draw_9(self, x: int, y: int, bg: TextualColor = TextualColor.BLACK, fg: TextualColor = TextualColor.WHITE):
        self._screen.set_cell(x, y, '9', bg, fg)
        self._screen.set_cell(x+1, y, '9', bg, fg)
        self._screen.set_cell(x+2, y, '9', bg, fg)
        self._screen.set_cell(x, y+1, '9', bg, fg)
        self._screen.set_cell(x+2, y+1, '9', bg, fg)
        self._screen.set_cell(x, y+2, '9', bg, fg)
        self._screen.set_cell(x+1, y+2, '9', bg, fg)
        self._screen.set_cell(x+2, y+2, '9', bg, fg)
        self._screen.set_cell(x+2, y+3, '9', bg, fg)
        self._screen.set_cell(x+2, y+4, '9', bg, fg)

    def _draw_0(self, x: int, y: int, bg: TextualColor = TextualColor.BLACK, fg: TextualColor = TextualColor.WHITE):
        self._screen.set_cell(x, y, '0', bg, fg)
        self._screen.set_cell(x+1, y, '0', bg, fg)
        self._screen.set_cell(x+2, y, '0', bg, fg)
        self._screen.set_cell(x, y+1, '0', bg, fg)
        self._screen.set_cell(x+2, y+1, '0', bg, fg)
        self._screen.set_cell(x, y+2, '0', bg, fg)
        self._screen.set_cell(x+2, y+2, '0', bg, fg)
        self._screen.set_cell(x, y+3, '0', bg, fg)
        self._screen.set_cell(x+2, y+3, '0', bg, fg)
        self._screen.set_cell(x, y+4, '0', bg, fg)
        self._screen.set_cell(x+1, y+4, '0', bg, fg)
        self._screen.set_cell(x+2, y+4, '0', bg, fg)

def main():
    controller = Pilot15Controller()
    screen = VirtualTextualScreen(67, 80)
    terminal_renderer = TerminalScreenRenderer(screen)
    view = Pilot15View(controller, screen)
    view.render()
    
    keyboard_control = KeyboardControl()
    while True:
        cmd = keyboard_control.get_next_command_from_input()
        if cmd != BoardCommand.NOP:
            controller.process_command(cmd)
    
if __name__ == "__main__":
    main()
