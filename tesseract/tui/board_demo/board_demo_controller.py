from tesseract.board_command import BoardCommand
from tesseract.board_controller import BoardController
from tesseract.tui.board_demo.board_demo_nop_model import BoardDemoNopModel


class BoardDemoController(BoardController):
    def __init__(self, board_model: BoardDemoNopModel):
        super().__init__(board_model)
        self._dimension_size = next((size for size in self._sizes() if size > 1), 3)

    def _sizes(self) -> list[int]:
        return [
            self._board_model.get_size_x(),
            self._board_model.get_size_y(),
            self._board_model.get_size_z(),
            self._board_model.get_size_t(),
        ]

    def _dimension_count(self) -> int:
        sizes = self._sizes()
        if all(size == 0 for size in sizes):
            return 0
        return max((index + 1 for index, size in enumerate(sizes) if size != 1), default=0)

    def is_legal(self, board_cmd: BoardCommand) -> bool:
        if board_cmd == BoardCommand.PLUS_DIM:
            return self._dimension_count() < 4
        if board_cmd == BoardCommand.MINUS_DIM:
            return self._dimension_count() > 0
        if board_cmd == BoardCommand.FLAT_VIEW:
            return True
        return False

    def process_command(self, board_cmd: BoardCommand) -> None:
        if board_cmd == BoardCommand.NOP:
            self._report_illegal_command(board_cmd)
            self.emit_model_changed()
            return
        super().process_command(board_cmd)

    def _apply_command(self, board_cmd: BoardCommand) -> bool:
        if board_cmd == BoardCommand.FLAT_VIEW:
            self._flat_view = not self._flat_view
            return True

        sizes = self._sizes()
        dimension_count = self._dimension_count()

        if board_cmd == BoardCommand.PLUS_DIM:
            if all(size == 0 for size in sizes):
                sizes = [self._dimension_size, 1, 1, 1]
            else:
                sizes[dimension_count] = self._dimension_size
        elif board_cmd == BoardCommand.MINUS_DIM:
            sizes[dimension_count - 1] = 1
        else:
            return False

        self._board_model.set_dimensions(*sizes)
        return True
