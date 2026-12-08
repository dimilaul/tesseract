import time

from tesseract.board_status import BoardStatus
from tesseract.board_model import BoardModel
from tesseract.board_command import BoardCommand
from tesseract.event_queue import EventQueue, ModelChangedEvent

class BoardController:
    """
    Manage the 4D TUI with arrows + WASD + shuffle + order
    """

    def __init__(self, board_model: BoardModel):
        self._board_model = board_model
        self._flat_view = False
        self._model_event_queue = EventQueue()

    def is_flat(self)->bool:
        return self._flat_view
        
    def get_board_model(self)->BoardModel:
        return self._board_model

    def get_event_queue(self)->EventQueue:
        return self._model_event_queue

    def emit_model_changed(self)->None:
        self._model_event_queue.emit(ModelChangedEvent(self._board_model))

    def is_legal(self, board_cmd: BoardCommand)->bool:
        if board_cmd == BoardCommand.NOP:
            return True
        return False

    def _apply_command(self, board_cmd: BoardCommand)->bool:
        return False

    def _report_illegal_command(self, board_cmd):
        self._board_model.set_status(BoardStatus.ILLEGAL_MOVE)
        self.emit_model_changed()
        time.sleep(0.2)
        self._board_model.set_status(BoardStatus.GAMEPLAY)
        self.emit_model_changed()

    def _report_solved(self, board_cmd):
        self._board_model.set_status(BoardStatus.SOLVED)
        self.emit_model_changed()

    def _report_gameplay(self, board_cmd):
        self._board_model.set_status(BoardStatus.GAMEPLAY)

    def _report_lost(self, board_cmd):
        self._board_model.set_status(BoardStatus.LOST)
    
    def process_command(self, board_cmd: BoardCommand)->None:
        if board_cmd == BoardCommand.NOP:
            return
        if self.is_legal(board_cmd):
            apply_result = self._apply_command(board_cmd)
            if not apply_result:
                self._report_illegal_command(board_cmd)
        else:
            self._report_illegal_command(board_cmd)
        self.emit_model_changed()
