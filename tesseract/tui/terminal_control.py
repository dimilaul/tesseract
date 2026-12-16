# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Dimi Laul


from tesseract.virtual_screen.text_color import TextColor

class TerminalControl:
    BOARD_TUI_HEIGHT = 12


    # ansi term colors
    BG_BLACK = "\033[40m"
    BG_RED = "\033[41m"
    BG_GREEN = "\033[42m"
    BG_CYAN = "\033[46m"
    BG_GRAY = "\033[48m"
    BG_WHITE = "\033[47m"
    BG_ORANGE = "\033[48;5;208m"
    BG_YELLOW = "\033[48;5;226m"
    BG_DEFAULT = "\033[49m"
    FG_RED = "\033[31m"
    FG_GREEN = "\033[33m"
    FG_CYAN = "\033[36m"
    FG_GRAY = "\033[48m"
    FG_WHITE = "\033[37m"
    FG_BLACK = "\033[30m"
    FG_DEFAULT = "\033[39m"
    FG_ORANGE = "\033[38;5;208m"
    FG_YELLOW = "\033[38;5;226m"
    TERMCOLOR_RESET = "\033[0m"

    _BG_COLOR_COMMANDS = {
        TextColor.BLACK: BG_BLACK,
        TextColor.GREEN: BG_GREEN,
        TextColor.CYAN: BG_CYAN,
        TextColor.GRAY: BG_CYAN,
        TextColor.RED: BG_RED,
        TextColor.WHITE: BG_WHITE,
        TextColor.ORANGE: BG_ORANGE,
        TextColor.YELLOW: BG_YELLOW,
    }

    _FG_COLOR_COMMANDS = {
        TextColor.BLACK: FG_BLACK,
        TextColor.GREEN: FG_GREEN,
        TextColor.CYAN: FG_CYAN,
        TextColor.GRAY: FG_CYAN,
        TextColor.RED: FG_RED,
        TextColor.WHITE: FG_WHITE,
        TextColor.ORANGE: FG_ORANGE,
        TextColor.YELLOW: FG_YELLOW,
    }
    
    def __init__(self):
        pass
    
    def background_color_to_terminal_command(self, color: TextColor)->str:
        return self._BG_COLOR_COMMANDS.get(color, "")
        
    def foreground_color_to_terminal_command(self, color: TextColor)->str:
        return self._FG_COLOR_COMMANDS.get(color, "")

    def surround_in_background(self, a_str: str, color: TextColor)->str:
        cmd = self.background_color_to_terminal_command(color)
        if not cmd:
            return a_str
        return f"{cmd}{a_str}{self.BG_DEFAULT}"

    def surround_in_foreground(self, a_str: str, color: TextColor)->str:
        cmd = self.foreground_color_to_terminal_command(color)
        if not cmd:
            return a_str
        return f"{cmd}{a_str}{self.FG_DEFAULT}"

    def raise_lines(self, num_lines: int)->str:
        if num_lines <= 0:
            return ""
        return f"\033[{num_lines}A"
        
    def get_header_line(self, height: int, background_color: TextColor)->str:
        header_line = f"{self.raise_lines(height)}{self.background_color_to_terminal_command(background_color)}\r"
        return header_line

    def get_footer_line(self)->str:
        footer_line = self.TERMCOLOR_RESET
        return footer_line

