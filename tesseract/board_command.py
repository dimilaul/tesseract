# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Dimi Laul

from enum import Enum

class BoardCommand(Enum):
    NOP = 0
    MOVE_UP = 1
    MOVE_DOWN = 2
    MOVE_RIGHT = 3
    MOVE_LEFT = 4
    MOVE_UPSQ = 5
    MOVE_DOWNSQ = 6
    MOVE_LEFTSQ = 7
    MOVE_RIGHTSQ = 8
    SHUFFLE = 9
    ORDER = 10
    TIMER = 11
    REVERSE_CONTROLS = 12
    FLAT_VIEW = 13
    INCREASE_SHUFFLE = 14
    DECREASE_SHUFFLE = 15
    PLUS_DIM = 16
    MINUS_DIM = 17
    RESTART = 18
    FASTER = 19
    SLOWER = 20

class BoardCommandSet:
    MOVES: list[BoardCommand] = [BoardCommand.MOVE_LEFT,
                                         BoardCommand.MOVE_RIGHT,
                                         BoardCommand.MOVE_UP,
                                         BoardCommand.MOVE_DOWN,
                                         BoardCommand.MOVE_LEFTSQ,
                                         BoardCommand.MOVE_RIGHTSQ,
                                         BoardCommand.MOVE_UPSQ,
                                         BoardCommand.MOVE_DOWNSQ]
    SHUFFLES: list[BoardCommand] = [BoardCommand.SHUFFLE,
                                            BoardCommand.ORDER,
                                            BoardCommand.INCREASE_SHUFFLE,
                                            BoardCommand.DECREASE_SHUFFLE]
    DIM_CONTROLS: list[BoardCommand] = [BoardCommand.PLUS_DIM, BoardCommand.MINUS_DIM]
    SPEED_CONTROLS: list[BoardCommand] = [BoardCommand.FASTER, BoardCommand.SLOWER]