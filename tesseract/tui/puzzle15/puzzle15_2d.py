# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Dimi Laul

from tesseract.tui.terminal_screen import TerminalScreenRenderer
from tesseract.tui.keyboard_control import KeyboardControl
from tesseract.board_command import BoardCommand
from tesseract.virtual_screen.puzzle15.puzzle15_on_virtual_screen import Puzzle15OnVirtualScreen
from tesseract.puzzle15.puzzle15_board_model_2d import Puzzle15BoardModel2D

def main():
    model = Puzzle15BoardModel2D()
    puzzle15 = Puzzle15OnVirtualScreen(model, flat_view=True)
    _ = TerminalScreenRenderer(puzzle15.get_screen())
    puzzle15.render_view()
    
    keyboard_control = KeyboardControl(to_shuffle=True)
    while True:
        cmd = keyboard_control.get_next_command_from_input()
        if cmd != BoardCommand.NOP:
            puzzle15.process_command_by_controller(cmd)
    
if __name__ == "__main__":
    main()
