from tesseract.tui.terminal.terminal_screen import TerminalScreenRenderer
from tesseract.tui.keyboard_control import KeyboardControl
from tesseract.board_command import BoardCommand
from tesseract.puzzle15.virtual_puzzle15 import VirtualPuzzle15

def main():
    puzzle15 = VirtualPuzzle15()
    _ = TerminalScreenRenderer(puzzle15.get_screen())
    puzzle15.render_view()
    
    keyboard_control = KeyboardControl()
    while True:
        cmd = keyboard_control.get_next_command_from_input()
        if cmd != BoardCommand.NOP:
            puzzle15.process_command_by_controller(cmd)
    
if __name__ == "__main__":
    main()
