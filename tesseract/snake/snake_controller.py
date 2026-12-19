# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Dimi Laul

from threading import Timer

from tesseract.board_controller import BoardController
from tesseract.board_command import BoardCommand
from tesseract.snake.snake_model import SnakeModel
from tesseract.board_status import BoardStatus


class SnakeController(BoardController):
    def __init__(self, model: SnakeModel):
        super().__init__(model)
        self._next_move = BoardCommand.MOVE_RIGHT
        self._move_timer = None

    def is_timer_legal(self):
        return True

    def _start_move_timer(self):
        self._move_timer = Timer(self.get_timer_interval(), self.timer)
        self._move_timer.daemon = True
        self._move_timer.start()

    def is_move_legal(self, move):
        if self._move_timer is None or not self._move_timer.is_alive():
            self._start_move_timer()
        if move in [BoardCommand.MOVE_UPSQ, BoardCommand.MOVE_DOWNSQ] and self.get_board_model().get_size_t() < 2:
            return False
        if move in [BoardCommand.MOVE_LEFTSQ, BoardCommand.MOVE_RIGHTSQ] and self.get_board_model().get_size_z() < 2:
            return False
        if move in [BoardCommand.MOVE_UP, BoardCommand.MOVE_DOWN] and self.get_board_model().get_size_y() < 2:
            return False
        if move in [BoardCommand.MOVE_LEFT, BoardCommand.MOVE_RIGHT] and self.get_board_model().get_size_x() < 2:
            return False
        return True

    def is_restart_legal(self)->bool:
        return self._board_model.is_game_finished()
    
    def is_speed_control_command_legal(self, cmd: BoardCommand)->bool:
        if cmd == BoardCommand.FASTER:
            return self._board_model.get_speed() < SnakeModel.MAX_SPEED
        if cmd == BoardCommand.SLOWER:
            return self._board_model.get_speed() > 0
        return False
            
    def timer(self)->bool:
        move = self._next_move
        if not self._board_model.allowed_move(move):
            move = self._board_model.get_move()
        self._board_model.move(move)
        self.emit_model_changed()
        self._start_move_timer()
        return True

    def move(self, move_cmd: BoardCommand)->bool:
        self.get_board_model().set_move(move_cmd)
        return True

    def get_timer_interval(self)->float:
        if self._board_model.get_speed():
            return 5.0 / self._board_model.get_speed()
        return 100.0

    def restart(self)->bool:
        return False

    def faster(self)->bool:
        self._board_model.set_speed(self._board_model.get_speed() + 1)
        return True

    def slower(self)->bool:
        self._board_model.set_speed(self._board_model.get_speed() - 1)
        return True
