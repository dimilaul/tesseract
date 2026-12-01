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
        cell_width: int = 2,
        cell_height:int = 1,
        cell_left_diag_span: int = 1,
        cell_right_diag_span: int = 2):
        
        self._screen = virtual_screen
        self._cell_height = cell_height
        self._cell_width = cell_width
        self._cell_left_diag_span = cell_left_diag_span
        self._cell_right_diag_span = cell_right_diag_span
        self._board_controller = board_controller
        self._event_queue = board_controller.get_event_queue()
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

    def _square_screen_width(self) -> int:
        model = self._board_controller.get_board_model()
        return model.get_size_t() * (self._cell_width + 1) + 1

    def _square_screen_height(self) -> int:
        model = self._board_controller.get_board_model()
        return model.get_size_z() * (self._cell_height + 1) + 1

    def _render_board_frame(self):
        model = self._board_controller.get_board_model()
        square_w = self._square_screen_width()
        square_h = self._square_screen_height()
        gap_x = self._cell_right_diag_span
        gap_y = self._cell_left_diag_span
        cell_width_with_borders = self._cell_width + 2
        cell_height_with_borders = self._cell_height + 2
        square_width = cell_width_with_borders * (self._board_controller.get_board_model().get_size_x() - 1 ) + self._cell_width + 1 
        square_height = cell_height_with_borders * (self._board_controller.get_board_model().get_size_y() - 1 ) + self._cell_height+ 1 
        corner00x = ( self._board_controller.get_board_model().get_size_t()  - 1 ) * (self._cell_left_diag_span + square_width)
        for square_i in range(0, model.get_size_y()):
            for square_j in range(0, model.get_size_x()):
                corner_on_screen_x = corner00x + square_j * (square_width + self._cell_right_diag_span)
                corner_on_screen_y = square_i * (square_height + self._cell_left_diag_span)
                self._render_board_square(square_i, square_j, corner_on_screen_x, corner_on_screen_y)
                if square_i > 0 and self._cell_left_diag_span > 0:
                    self._render_board_left_diagonal(square_i, square_j, corner_on_screen_x, corner_on_screen_y)
                if square_j > 0 and self._cell_right_diag_span > 0:
                    self._render_board_right_diagonal(square_i, square_j, corner_on_screen_x, corner_on_screen_y)

    def _render_board_square(self, square_i: int, square_j: int, corner_on_screen_x: int, corner_on_screen_y: int):
        raise NotImplementedError("Subclasses must implement the _render_board_square method.")

    def _render_board_left_diagonal(self, square_i: int, square_j: int, corner_on_screen_x: int, corner_on_screen_y: int):
        pass

    def _render_board_right_diagonal(self, square_i: int, square_j: int, corner_on_screen_x: int, corner_on_screen_y: int):
        pass