from typing import Optional

from tesseract.board_controller import BoardController
from tesseract.board_view import BoardView, VirtualTextualScreen
from tesseract.tui.terminal.terminal_control import TerminalControl
from tesseract.tui.terminal.terminal_screen import TerminalScreenRenderer
from tesseract.tui.keyboard_control import KeyboardControl
from tesseract.board_command import BoardCommand
from tesseract.textual_color import TextualColor
from tesseract.puzzle15.puzzle15_board_model import Puzzle15BoardModel

class Puzzle15BoardController(BoardController):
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

