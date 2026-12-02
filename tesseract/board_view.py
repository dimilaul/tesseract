from tesseract.board_model import BoardModel
from enum import Enum
from tesseract.board_controller import BoardController
from tesseract.board_command import BoardCommand
from tesseract.event_queue import ModelChangedEvent
from tesseract.virtual_textual_screen import VirtualTextualScreen
from tesseract.textual_color import TextualColor

class BoardView:
    """
    Generic ASCII-graphical representation of a 4D board
    """
    def __init__(self,
        board_controller: BoardController,
        virtual_screen: VirtualTextualScreen,
        cell_size,
        cell_left_diag_span,
        cell_right_diag_span):
        
        self._screen = virtual_screen
        self._cell_size = cell_size
        self._cell_left_diag_span = cell_left_diag_span
        self._cell_right_diag_span = cell_right_diag_span
        self._board_controller = board_controller
        self._event_queue = board_controller.get_event_queue()
        self._gap_x = 0 if self._cell_right_diag_span else 1
        self._gap_y = 0 if self._cell_left_diag_span else 1
        if self._event_queue is not None:
            self._event_queue.subscribe(self._on_model_changed)

        self.clear()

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
        
    def get_screen(self)->VirtualTextualScreen:
        return self._screen

    def _render_board(self):
        pass

    def get_board_model(self)->BoardModel:
        return self._board_controller.get_board_model()


    def _square_size(self) -> int:
        square_size = (self._cell_size + 1) * self.get_board_model().get_size_x() + 1 
        return square_size
    

    def _get_corner_00(self) -> int:
        corner_00x = (self.get_board_model().get_size_t() - 1) * (self._cell_left_diag_span + self._square_size()) + 1
        corner_00y = 1
        return (corner_00x, corner_00y)

    def _render_board_frame(self):
        model = self._board_controller.get_board_model()
        square_s = self._square_size()
        corner00x, corner00y = self._get_corner_00()
        for square_x in range(0, model.get_size_x()):
            for square_y in range(0, model.get_size_y()):
                square_corner_x, square_corner_y = self._get_square_corner(square_x, square_y)
                self._render_board_square(square_x, square_y, square_corner_x, square_corner_y)
                if square_y > 0 and self._cell_left_diag_span > 0:
                    self._render_board_left_diagonal(square_x, square_y, square_corner_x, square_corner_y)
                if square_x > 0 and self._cell_right_diag_span > 0:
                    self._render_board_right_diagonal(square_x, square_y, square_corner_x, square_corner_y)

    def _render_board_square(self, square_i: int, square_j: int, corner_on_screen_x: int, corner_on_screen_y: int):
        raise NotImplementedError("Subclasses must implement the _render_board_square method.")

    def _render_board_left_diagonal(self, square_i: int, square_j: int, corner_on_screen_x: int, corner_on_screen_y: int):
        pass

    def _render_board_right_diagonal(self, square_i: int, square_j: int, corner_on_screen_x: int, corner_on_screen_y: int):
        pass

    def _get_square_corner(self, square_x, square_y):
        corner00x, corner00y = self._get_corner_00()
        square_s = self._square_size()
        square_corner_x = corner00x + square_x * (square_s + self._cell_right_diag_span) - square_y * (square_s + self._cell_left_diag_span)
        square_corner_y = corner00y + square_y * (self._cell_left_diag_span + square_s) + square_x * (self._cell_right_diag_span + square_s)
        return (square_corner_x, square_corner_y)