# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Dimi Laul

import sys
import termios
import tty

from tesseract.board_command import BoardCommand

class KeyboardControl:
    def __init__(self, to_shuffle=False):
        self._to_shuffle = to_shuffle
        

    def getch(self):
        fd = sys.stdin.fileno()
        old_settings = termios.tcgetattr(fd)
        try:
        # Use cbreak mode to keep Ctrl+C signal handling active
            tty.setcbreak(fd)
            ch = sys.stdin.read(1)
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
        return ch

    def parse_input(self, inp)->BoardCommand:
        cmd = BoardCommand.NOP
        if inp == 65:
            cmd = BoardCommand.MOVE_UP
        elif inp == 66:
            cmd = BoardCommand.MOVE_DOWN
        elif inp == 67:
            cmd = BoardCommand.MOVE_RIGHT
        elif inp == 68:
            cmd = BoardCommand.MOVE_LEFT
        elif inp in (ord('w'), ord('W')):
            cmd = BoardCommand.MOVE_UPSQ
        elif inp in (ord('s'), ord('S')):
            cmd = BoardCommand.MOVE_DOWNSQ
        elif inp in (ord('d'), ord('D')):
            cmd = BoardCommand.MOVE_RIGHTSQ
        elif inp in (ord('a'), ord('A')):
            cmd = BoardCommand.MOVE_LEFTSQ
        elif inp == 10 or inp == ord(' '):
            if self._to_shuffle:
                cmd = BoardCommand.SHUFFLE
            else:
                cmd = BoardCommand.RESTART
        elif inp in (ord('o'), ord('O')):
            cmd = BoardCommand.ORDER
        elif inp in (ord('r'), ord('R')):
            cmd = BoardCommand.REVERSE_CONTROLS
        elif inp in (ord('t'), ord('T')):
            cmd = BoardCommand.TIMER
        elif inp in (ord('f'), ord('F')):
            cmd = BoardCommand.FLAT_VIEW
        elif inp == ord('+'):
            if self._to_shuffle:
                cmd = BoardCommand.INCREASE_SHUFFLE
            else:
                cmd = BoardCommand.FASTER
        elif inp == ord('-'):
            if self._to_shuffle:
                cmd = BoardCommand.DECREASE_SHUFFLE
            else:
                cmd = BoardCommand.SLOWER
        elif inp in (ord('p'), ord('P')):
            cmd = BoardCommand.PLUS_DIM
        elif inp in (ord('m'), ord('M')):
            cmd = BoardCommand.MINUS_DIM
        return cmd

        
    def get_next_command_from_input(self)->BoardCommand:
        while True:
            c = self.getch()
            if ord(c) == 91 or ord(c) == 27:
                continue
            cmd = self.parse_input(ord(c))
            return cmd

