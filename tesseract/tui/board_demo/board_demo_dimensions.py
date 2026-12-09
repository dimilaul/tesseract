from tesseract.tui.board_demo.board_demo_nop_model import BoardDemoNopModel
from tesseract.tui.board_demo.board_demo_nop_controller import BoardDemoNopController
from tesseract.tui.board_demo.board_demo_nop_view import BoardDemoNopView
from tesseract.virtual_screen.virtual_textual_screen import VirtualTextualScreen
from tesseract.tui.terminal_screen import TerminalScreenRenderer
from tesseract.tui.keyboard_control import KeyboardControl
from tesseract.board_command import BoardCommand

def main():
    screen = VirtualTextualScreen(60, 60)

    model = BoardDemoNopModel(3, 3, 1, 1)
    controller = BoardDemoNopController(model)
    view = BoardDemoNopView(controller, screen)

    _ = TerminalScreenRenderer(screen)
    view.render()

    keyboard_control = KeyboardControl()
    while True:
        cmd = keyboard_control.get_next_command_from_input()
        if cmd != BoardCommand.NOP:
            controller.process_command(cmd)

if __name__ == "__main__":
    main()