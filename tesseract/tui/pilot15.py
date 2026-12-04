from tesseract.board_view import VirtualTextualScreen
from tesseract.tui.terminal.terminal_screen import TerminalScreenRenderer
from tesseract.tui.keyboard_control import KeyboardControl
from tesseract.board_command import BoardCommand
from tesseract.puzzle15.puzzle15_board_controller import Puzzle15BoardController
from tesseract.puzzle15.puzzle15_board_view import Puzzle15BlocksView

def main():
    controller = Puzzle15BoardController()
    screen = VirtualTextualScreen(67, 80)
    _ = TerminalScreenRenderer(screen)
    view = Puzzle15BlocksView(controller, screen)
    view.render()
    
    keyboard_control = KeyboardControl()
    while True:
        cmd = keyboard_control.get_next_command_from_input()
        if cmd != BoardCommand.NOP:
            controller.process_command(cmd)
    
if __name__ == "__main__":
    main()
