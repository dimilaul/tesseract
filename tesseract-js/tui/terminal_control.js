// SPDX-License-Identifier: BSD-3-Clause
// Copyright (c) 2026, Dimi Laul

import { TextColor } from "../virtual_screen/text_color.js";

export class TerminalControl {
    static BOARD_TUI_HEIGHT = 12;

    // ansi term colors
    static BG_BLACK = "\x1b[40m";
    static BG_RED = "\x1b[41m";
    static BG_GREEN = "\x1b[42m";
    static BG_CYAN = "\x1b[46m";
    static BG_GRAY = "\x1b[48m";
    static BG_WHITE = "\x1b[47m";
    static BG_ORANGE = "\x1b[48;5;208m";
    static BG_YELLOW = "\x1b[48;5;226m";
    static BG_DEFAULT = "\x1b[49m";
    static FG_RED = "\x1b[31m";
    static FG_GREEN = "\x1b[33m";
    static FG_CYAN = "\x1b[36m";
    static FG_GRAY = "\x1b[48m";
    static FG_WHITE = "\x1b[37m";
    static FG_BLACK = "\x1b[30m";
    static FG_DEFAULT = "\x1b[39m";
    static FG_ORANGE = "\x1b[38;5;208m";
    static FG_YELLOW = "\x1b[38;5;226m";
    static TERMCOLOR_RESET = "\x1b[0m";

    static _BG_COLOR_COMMANDS = new Map([
        [TextColor.BLACK, TerminalControl.BG_BLACK],
        [TextColor.GREEN, TerminalControl.BG_GREEN],
        [TextColor.CYAN, TerminalControl.BG_CYAN],
        [TextColor.GRAY, TerminalControl.BG_CYAN],
        [TextColor.RED, TerminalControl.BG_RED],
        [TextColor.WHITE, TerminalControl.BG_WHITE],
        [TextColor.ORANGE, TerminalControl.BG_ORANGE],
        [TextColor.YELLOW, TerminalControl.BG_YELLOW],
    ]);

    static _FG_COLOR_COMMANDS = new Map([
        [TextColor.BLACK, TerminalControl.FG_BLACK],
        [TextColor.GREEN, TerminalControl.FG_GREEN],
        [TextColor.CYAN, TerminalControl.FG_CYAN],
        [TextColor.GRAY, TerminalControl.FG_CYAN],
        [TextColor.RED, TerminalControl.FG_RED],
        [TextColor.WHITE, TerminalControl.FG_WHITE],
        [TextColor.ORANGE, TerminalControl.FG_ORANGE],
        [TextColor.YELLOW, TerminalControl.FG_YELLOW],
    ]);

    constructor() {}

    background_color_to_terminal_command(color) {
        return TerminalControl._BG_COLOR_COMMANDS.get(color) ?? "";
    }

    foreground_color_to_terminal_command(color) {
        return TerminalControl._FG_COLOR_COMMANDS.get(color) ?? "";
    }

    surround_in_background(a_str, color) {
        const cmd = this.background_color_to_terminal_command(color);
        if (!cmd) {
            return a_str;
        }
        return `${cmd}${a_str}${TerminalControl.BG_DEFAULT}`;
    }

    surround_in_foreground(a_str, color) {
        const cmd = this.foreground_color_to_terminal_command(color);
        if (!cmd) {
            return a_str;
        }
        return `${cmd}${a_str}${TerminalControl.FG_DEFAULT}`;
    }

    raise_lines(num_lines) {
        if (num_lines <= 0) {
            return "";
        }
        return `\x1b[${num_lines}A`;
    }

    get_header_line(height, background_color) {
        return `${this.raise_lines(height)}${this.background_color_to_terminal_command(background_color)}\r`;
    }

    get_footer_line() {
        return TerminalControl.TERMCOLOR_RESET;
    }
}
