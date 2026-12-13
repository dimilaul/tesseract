# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Dimi Laul

from tesseract.tui.board_demo.board_demo_nop_model import BoardDemoNopModel
from tesseract.tui.board_demo.board_demo_controller import BoardDemoController
from tesseract.tui.board_demo.board_demo_nop_view import BoardDemoNopView
from tesseract.virtual_screen.virtual_textual_screen import VirtualTextualScreen
from tesseract.tui.terminal_screen import TerminalScreenRenderer
from tesseract.tui.keyboard_control import KeyboardControl
from tesseract.board_command import BoardCommand

def main():
    screen = VirtualTextualScreen(60, 60)

    model = BoardDemoNopModel(3, 3, 1, 1)
    controller = BoardDemoController(model)
    view = BoardDemoNopView(
        controller,
        screen,
        cell_left_diag_span=5,
        cell_right_diag_span=3,
    )

    _ = TerminalScreenRenderer(screen)
    view.render()

    keyboard_control = KeyboardControl()
    while True:
        cmd = keyboard_control.get_next_command_from_input()
        if cmd != BoardCommand.NOP:
            controller.process_command(cmd)

if __name__ == "__main__":
    main()