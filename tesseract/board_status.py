# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Dimi Laul

from enum import Enum

class BoardStatus(Enum):
    INITIAL = 0
    GAMEPLAY = 1
    SOLVED = 2
    ILLEGAL_MOVE = 3
    LOST = 4
    ATE = 5