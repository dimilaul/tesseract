# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Dimi Laul

import time

from tesseract.board_status import BoardStatus
from tesseract.board_model import BoardModel
from tesseract.board_command import BoardCommand, BoardCommandSet
from tesseract.event_queue import EventQueue, ModelChangedEvent

class BoardController:
    """
    Manage the 4D TUI with arrows + WASD + shuffle + order
    """

    def __init__(self, board_model: BoardModel):
        self._board_model = board_model
        self._flat_view = False
        self._to_flip = False
        self._model_event_queue = EventQueue()

    def should_flip_command(self)->bool:
        return self._to_flip

    def is_flat(self)->bool:
        return self._flat_view
        
    def get_board_model(self)->BoardModel:
        return self._board_model

    def get_event_queue(self)->EventQueue:
        return self._model_event_queue

    def emit_model_changed(self)->None:
        self._model_event_queue.emit(ModelChangedEvent(self._board_model))

    def _apply_command(self, board_cmd: BoardCommand)->bool:
        if board_cmd in BoardCommandSet.MOVES:
            if self.should_flip_command():
                reverse_board_cmd = self.flip_command(board_cmd)
                if not self._board_model.allowed_move(reverse_board_cmd):
                    self._report_illegal_command(reverse_board_cmd)
                    return True
                board_cmd = reverse_board_cmd

        if board_cmd in BoardCommandSet.MOVES:
            return self.move(board_cmd)
        if board_cmd == BoardCommand.FLAT_VIEW:
            return self.reverse_flat_view()
        if board_cmd == BoardCommand.DECREASE_SHUFFLE:
            return self.decrease_shuffle()
        if board_cmd == BoardCommand.INCREASE_SHUFFLE:
            return self.increase_shuffle()
        if board_cmd == BoardCommand.MINUS_DIM:
            return self.minus_dim()
        if board_cmd == BoardCommand.PLUS_DIM:
            return self.plus_dim()
        if board_cmd == BoardCommand.TIMER:
            return self.timer()
        if board_cmd == BoardCommand.REVERSE_CONTROLS:
            return self.reverse_controls()
        if board_cmd == BoardCommand.SHUFFLE:
            return self.shuffle()
        if board_cmd == BoardCommand.ORDER:
            return self.order()
        if board_cmd == BoardCommand.RESTART:
            return self.restart()
        if board_cmd == BoardCommand.FASTER:
            return self.faster()
        if board_cmd == BoardCommand.SLOWER:
            return self.slower()
        if board_cmd == BoardCommand.NOP:
            return False
        return False

    def _report_illegal_command(self, board_cmd: BoardCommand)->None:
        self._board_model.set_status(BoardStatus.ILLEGAL_MOVE)
        self.emit_model_changed()
        time.sleep(0.2)
        self._board_model.set_status(BoardStatus.GAMEPLAY)
        self.emit_model_changed()

    def _report_solved(self)->None:
        self._board_model.set_status(BoardStatus.SOLVED)
        self.emit_model_changed()

    def _report_gameplay(self)->None:
        self._board_model.set_status(BoardStatus.GAMEPLAY)

    def _report_lost(self)->None:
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

    def reverse_controls(self)->None:
        self._to_flip = not self._to_flip
        return True

    def flip_command(self, board_cmd: BoardCommand)->BoardCommand:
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

    def move(self, move_cmd: BoardCommand)->bool:
        return False

    def shuffle(self)->bool:
        return False

    def order(self)->bool:
        return False

    def timer(self)->bool:
        return False

    def minus_dim(self)->bool:
        return False

    def plus_dim(self)->bool:
        return False

    def increase_shuffle(self)->bool:
        return False

    def decrease_shuffle(self)->bool:
        return False

    def reverse_flat_view(self)->bool:
        self._flat_view = not self._flat_view
        return True

    def restart(self)->bool:
        return False

    def faster(self)->bool:
        return False

    def slower(self)->bool:
        return False

    def is_move_legal(self, move: BoardCommand)->bool:
        return False

    def is_timer_legal(self)->bool:
        return False

    def is_shuffle_command_legal(self, cmd: BoardCommand)->bool:
        return False

    def is_reverse_control_legal(self, cmd: BoardCommand)->bool:
        return False

    def is_dimension_control_legal(self, cmd: BoardCommand)->bool:
        return False

    def is_restart_legal(self)->bool:
        return False

    def is_speed_control_command_legal(self, cmd: BoardCommand)->bool:
        return False

    def is_legal(self, cmd: BoardCommand)->bool:
        if cmd == BoardCommand.NOP:
            return False
        if cmd in BoardCommandSet.MOVES:
            if self.should_flip_command():
                cmd = self.flip_command(cmd)
            return self.is_move_legal(cmd)
        if cmd in BoardCommandSet.SHUFFLES:
            return self.is_shuffle_command_legal(cmd)
        if cmd in BoardCommandSet.DIM_CONTROLS:
            return self.is_dimension_control_legal(cmd)
        if cmd == BoardCommand.REVERSE_CONTROLS:
            return self.is_reverse_control_legal()
        if cmd == BoardCommand.FLAT_VIEW:
            return True
        if cmd == BoardCommand.TIMER:
            return self.is_timer_legal()
        if cmd == BoardCommand.RESTART:
            return self.is_restart_legal()
        if cmd in BoardCommandSet.SPEED_CONTROLS:
            return self.is_speed_control_command_legal(cmd)
        return False
