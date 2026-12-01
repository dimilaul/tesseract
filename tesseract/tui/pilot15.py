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

    def can_move_up(self)->bool:
        return False

    def can_move_down(self)->bool:
        return False
    
    def can_move_left(self)->bool:
        return False
    
    def can_move_right(self)->bool:
        return False

    def  move_up(self)->None:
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
        super().__init__(controller, screen, 2, 1, 1, 2)
        
    def _render_board(self):
        self._screen.clear()
        self._render_board_frame()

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
        step_x = self._cell_width + 1
        step_y = self._cell_height + 1
        square_w = self._square_screen_width()
        square_h = self._square_screen_height()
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
                self._screen.set_cell(sx, sy, ch, TextualColor.BLACK, TextualColor.WHITE)

    def _render_cell_value(self, x: int, y: int, value: int):
        pass

def main():
    controller = Pilot15Controller()
    screen = VirtualTextualScreen(40, 80)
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
