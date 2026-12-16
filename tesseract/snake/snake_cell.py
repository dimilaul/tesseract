# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Dimi Laul

from enum import Enum


class SnakeCell(Enum):
    EMPTY = 0
    HEAD = 1
    TAIL = 2
    FOOD = 3
