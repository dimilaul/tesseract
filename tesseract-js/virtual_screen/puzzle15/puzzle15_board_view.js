// SPDX-License-Identifier: BSD-3-Clause
// Copyright (c) 2026, Dimi Laul

import { VirtualScreenBoardView } from "../virtual_screen_board_view.js";
import { TextColor } from "../text_color.js";

export class Puzzle15View extends VirtualScreenBoardView {
    constructor(board_controller, virtual_screen = null) {
        super(board_controller, virtual_screen, 8, 5, 3);
        if (!this.is_4d()) {
            this._shift_x = 13;
        }
    }

    _render_instructions(is_flat = false) {
        this.print_on_screen(1,  1, TextColor.BLACK, TextColor.GREEN, "Use arrow keys.         ");
        this.print_on_screen(1,  2, TextColor.BLACK, TextColor.GREEN, "to move the pieces     ");
        this.print_on_screen(1,  3, TextColor.BLACK, TextColor.GREEN, "inside the square     ");

        if (this.is_4d()) {
            this.print_on_screen(1,  4, TextColor.BLACK, TextColor.GREEN, "                     ");
            this.print_on_screen(1,  5, TextColor.BLACK, TextColor.GREEN, "Use WASD keys.      ");
            this.print_on_screen(1,  6, TextColor.BLACK, TextColor.GREEN, "to move the pieces ");
            this.print_on_screen(1,  7, TextColor.BLACK, TextColor.GREEN, "from square       ");
            this.print_on_screen(1,  8, TextColor.BLACK, TextColor.GREEN, "to square.       ");
            this.print_on_screen(1,  9, TextColor.BLACK, TextColor.GREEN, "                ");
            this.print_on_screen(1, 10, TextColor.BLACK, TextColor.GREEN, "Directions:    ");
            this.print_on_screen(1, 11, TextColor.BLACK, TextColor.GREEN, "              ");

            if (is_flat) {
                this.print_on_screen(1, 12, TextColor.BLACK, TextColor.GREEN, "     W                  ");
                this.print_on_screen(1, 13, TextColor.BLACK, TextColor.GREEN, "                        ");
                this.print_on_screen(1, 14, TextColor.BLACK, TextColor.GREEN, " A       D              ");
                this.print_on_screen(1, 15, TextColor.BLACK, TextColor.GREEN, "                        ");
                this.print_on_screen(1, 16, TextColor.BLACK, TextColor.GREEN, "     S                  ");
                this.print_on_screen(1, 17, TextColor.BLACK, TextColor.GREEN, "                        ");
            } else {
                this.print_on_screen(1, 12, TextColor.BLACK, TextColor.GREEN, "A    W       ");
                this.print_on_screen(1, 13, TextColor.BLACK, TextColor.GREEN, " \\  /       ");
                this.print_on_screen(1, 14, TextColor.BLACK, TextColor.GREEN, "  \\/       ");
                this.print_on_screen(1, 15, TextColor.BLACK, TextColor.GREEN, "  /\\      ");
                this.print_on_screen(1, 16, TextColor.BLACK, TextColor.GREEN, " /  \\    ");
                this.print_on_screen(1, 17, TextColor.BLACK, TextColor.GREEN, "S    D  ");
            }
        }

        if (is_flat) {
            this.print_on_screen(24,  2, TextColor.BLACK, TextColor.GREEN, " ");
            this.print_on_screen(23,  3, TextColor.BLACK, TextColor.GREEN, "  ");
            if (this.is_4d()) {
                this.print_on_screen(22,  4, TextColor.BLACK, TextColor.GREEN, "   ");
                this.print_on_screen(21,  5, TextColor.BLACK, TextColor.GREEN, "    ");
                this.print_on_screen(20,  6, TextColor.BLACK, TextColor.GREEN, "     ");
                this.print_on_screen(19,  7, TextColor.BLACK, TextColor.GREEN, "      ");
                this.print_on_screen(18,  8, TextColor.BLACK, TextColor.GREEN, "       ");
                this.print_on_screen(17,  9, TextColor.BLACK, TextColor.GREEN, "        ");
                this.print_on_screen(16, 10, TextColor.BLACK, TextColor.GREEN, "         ");
                this.print_on_screen(15, 11, TextColor.BLACK, TextColor.GREEN, "          ");
            }
        }

        if (!is_flat) {
            this.print_on_screen(51, 0, TextColor.BLACK, TextColor.GREEN, "Press Enter or Space        ");
            this.print_on_screen(51, 1, TextColor.BLACK, TextColor.GREEN, "to shuffle                  ");
            this.print_on_screen(51, 2, TextColor.BLACK, TextColor.GREEN, "                            ");
            this.print_on_screen(51, 3, TextColor.BLACK, TextColor.GREEN, "Press O to restore the order");
            this.print_on_screen(51, 4, TextColor.BLACK, TextColor.GREEN, "                            ");
            this.print_on_screen(51, 5, TextColor.BLACK, TextColor.GREEN, "Press R to reverse controls ");
            this.print_on_screen(51, 6, TextColor.BLACK, TextColor.GREEN, "from filled to empty cell   ");
        } else {
            this.print_on_screen(1, 50, TextColor.BLACK, TextColor.GREEN, "Press Enter or Space        ");
            this.print_on_screen(1, 51, TextColor.BLACK, TextColor.GREEN, "to shuffle                  ");
            this.print_on_screen(1, 52, TextColor.BLACK, TextColor.GREEN, "                            ");
            this.print_on_screen(1, 53, TextColor.BLACK, TextColor.GREEN, "Press O to restore the order");
            this.print_on_screen(1, 54, TextColor.BLACK, TextColor.GREEN, "                            ");
            this.print_on_screen(1, 55, TextColor.BLACK, TextColor.GREEN, "Press R to reverse controls ");
            this.print_on_screen(1, 56, TextColor.BLACK, TextColor.GREEN, "from filled to empty cell   ");
        }

        this.print_on_screen(60, 50, TextColor.BLACK, TextColor.WHITE, "Cells next to the   ");
        this.print_on_screen(60, 51, TextColor.BLACK, TextColor.WHITE, "empty one is  ");
        this.print_on_screen(73, 51, TextColor.CYAN, TextColor.WHITE, "cyan");
        this.print_on_screen(77, 51, TextColor.BLACK, TextColor.WHITE, "   ");
        this.print_on_screen(60, 52, TextColor.BLACK, TextColor.WHITE, "                    ");
        const shuffle_moves = String(this._board_controller._board_model.get_number_of_shuffle_moves()).padStart(3, " ");
        this.print_on_screen(60, 53, TextColor.BLACK, TextColor.GREEN, `Shuffle moves: ${shuffle_moves}  `);
        this.print_on_screen(60, 54, TextColor.BLACK, TextColor.GREEN, "                    ");

        if (this.is_4d()) {
            this.print_on_screen(60, 55, TextColor.GREEN, TextColor.WHITE, "The correct order is");
            this.print_on_screen(60, 56, TextColor.GREEN, TextColor.WHITE, "                    ");
            this.print_on_screen(60, 57, TextColor.GREEN, TextColor.WHITE, "                    ");
            this.print_on_screen(60, 58, TextColor.GREEN, TextColor.WHITE, "  1  2              ");
            this.print_on_screen(60, 59, TextColor.GREEN, TextColor.WHITE, "  3  4    5  6      ");
            this.print_on_screen(60, 60, TextColor.GREEN, TextColor.WHITE, "          7  8      ");
            this.print_on_screen(60, 61, TextColor.GREEN, TextColor.WHITE, " 9 10               ");
            this.print_on_screen(60, 62, TextColor.GREEN, TextColor.WHITE, "11 12   13 14       ");
            this.print_on_screen(60, 63, TextColor.GREEN, TextColor.WHITE, "        15          ");
        }
    }

    _render_digit(x, y, value, bg, fg) {
        if (value === 1) {
            this._draw_1(x, y, bg, fg);
        } else if (value === 2) {
            this._draw_2(x, y, bg, fg);
        } else if (value === 3) {
            this._draw_3(x, y, bg, fg);
        } else if (value === 4) {
            this._draw_4(x, y, bg, fg);
        } else if (value === 5) {
            this._draw_5(x, y, bg, fg);
        } else if (value === 6) {
            this._draw_6(x, y, bg, fg);
        } else if (value === 7) {
            this._draw_7(x, y, bg, fg);
        } else if (value === 8) {
            this._draw_8(x, y, bg, fg);
        } else if (value === 9) {
            this._draw_9(x, y, bg, fg);
        } else if (value === 0) {
            this._draw_0(x, y, bg, fg);
        }
    }

    _render_cell_value(screen_x, screen_y, value, x, y, z, t) {
        const fg = TextColor.WHITE;
        let bg = TextColor.BLACK;
        if (this._board_controller.get_board_model().is_neighbour_to_empty_cell(x, y, z, t)) {
            bg = TextColor.CYAN;
        }
        if (value > 9 && value !== 16) {
            this._render_digit(screen_x - 1, screen_y + 1, 1, bg, fg);
            this._render_digit(screen_x + 4, screen_y + 1, value - 10, bg, fg);
        } else if (value <= 9) {
            this._render_digit(screen_x + 2, screen_y + 1, value, bg, fg);
        }
    }

    _draw_1(x, y, bg = TextColor.BLACK, fg = TextColor.WHITE) {
        this.render_screen_cell(x + 2, y, 1, bg, fg);
        this.render_screen_cell(x + 2, y + 1, 1, bg, fg);
        this.render_screen_cell(x + 2, y + 2, 1, bg, fg);
        this.render_screen_cell(x + 2, y + 3, 1, bg, fg);
        this.render_screen_cell(x + 2, y + 4, 1, bg, fg);
    }

    _draw_2(x, y, bg = TextColor.BLACK, fg = TextColor.WHITE) {
        this.render_screen_cell(x, y, 2, bg, fg);
        this.render_screen_cell(x + 1, y, 2, bg, fg);
        this.render_screen_cell(x + 2, y, 2, bg, fg);
        this.render_screen_cell(x + 2, y + 1, 2, bg, fg);
        this.render_screen_cell(x + 2, y + 2, 2, bg, fg);
        this.render_screen_cell(x + 1, y + 2, 2, bg, fg);
        this.render_screen_cell(x, y + 2, 2, bg, fg);
        this.render_screen_cell(x, y + 3, 2, bg, fg);
        this.render_screen_cell(x, y + 4, 2, bg, fg);
        this.render_screen_cell(x + 1, y + 4, 2, bg, fg);
        this.render_screen_cell(x + 2, y + 4, 2, bg, fg);
    }

    _draw_3(x, y, bg = TextColor.BLACK, fg = TextColor.WHITE) {
        this.render_screen_cell(x, y, 3, bg, fg);
        this.render_screen_cell(x + 1, y, 3, bg, fg);
        this.render_screen_cell(x + 2, y, 3, bg, fg);
        this.render_screen_cell(x + 2, y + 1, 3, bg, fg);
        this.render_screen_cell(x + 2, y + 2, 3, bg, fg);
        this.render_screen_cell(x + 1, y + 2, 3, bg, fg);
        this.render_screen_cell(x, y + 2, 3, bg, fg);
        this.render_screen_cell(x + 2, y + 3, 3, bg, fg);
        this.render_screen_cell(x + 2, y + 4, 3, bg, fg);
        this.render_screen_cell(x + 1, y + 4, 3, bg, fg);
        this.render_screen_cell(x, y + 4, 3, bg, fg);
    }

    _draw_4(x, y, bg = TextColor.BLACK, fg = TextColor.WHITE) {
        this.render_screen_cell(x, y, 4, bg, fg);
        this.render_screen_cell(x, y + 1, 4, bg, fg);
        this.render_screen_cell(x, y + 2, 4, bg, fg);
        this.render_screen_cell(x + 1, y + 2, 4, bg, fg);
        this.render_screen_cell(x + 2, y + 2, 4, bg, fg);
        this.render_screen_cell(x + 2, y, 4, bg, fg);
        this.render_screen_cell(x + 2, y + 1, 4, bg, fg);
        this.render_screen_cell(x + 2, y + 3, 4, bg, fg);
        this.render_screen_cell(x + 2, y + 4, 4, bg, fg);
    }

    _draw_5(x, y, bg = TextColor.BLACK, fg = TextColor.WHITE) {
        this.render_screen_cell(x, y, 5, bg, fg);
        this.render_screen_cell(x + 1, y, 5, bg, fg);
        this.render_screen_cell(x + 2, y, 5, bg, fg);
        this.render_screen_cell(x, y + 1, 5, bg, fg);
        this.render_screen_cell(x, y + 2, 5, bg, fg);
        this.render_screen_cell(x + 1, y + 2, 5, bg, fg);
        this.render_screen_cell(x + 2, y + 2, 5, bg, fg);
        this.render_screen_cell(x + 2, y + 3, 5, bg, fg);
        this.render_screen_cell(x + 2, y + 4, 5, bg, fg);
        this.render_screen_cell(x + 1, y + 4, 5, bg, fg);
        this.render_screen_cell(x, y + 4, 5, bg, fg);
    }

    _draw_6(x, y, bg = TextColor.BLACK, fg = TextColor.WHITE) {
        this.render_screen_cell(x, y, 6, bg, fg);
        this.render_screen_cell(x + 1, y, 6, bg, fg);
        this.render_screen_cell(x + 2, y, 6, bg, fg);
        this.render_screen_cell(x, y + 1, 6, bg, fg);
        this.render_screen_cell(x, y + 2, 6, bg, fg);
        this.render_screen_cell(x + 1, y + 2, 6, bg, fg);
        this.render_screen_cell(x + 2, y + 2, 6, bg, fg);
        this.render_screen_cell(x + 2, y + 3, 6, bg, fg);
        this.render_screen_cell(x + 2, y + 4, 6, bg, fg);
        this.render_screen_cell(x + 1, y + 4, 6, bg, fg);
        this.render_screen_cell(x, y + 4, 6, bg, fg);
        this.render_screen_cell(x, y + 3, 6, bg, fg);
    }

    _draw_7(x, y, bg = TextColor.BLACK, fg = TextColor.WHITE) {
        this.render_screen_cell(x, y, 7, bg, fg);
        this.render_screen_cell(x + 1, y, 7, bg, fg);
        this.render_screen_cell(x + 2, y, 7, bg, fg);
        this.render_screen_cell(x + 2, y + 1, 7, bg, fg);
        this.render_screen_cell(x + 2, y + 2, 7, bg, fg);
        this.render_screen_cell(x + 2, y + 3, 7, bg, fg);
        this.render_screen_cell(x + 2, y + 4, 7, bg, fg);
    }

    _draw_8(x, y, bg = TextColor.BLACK, fg = TextColor.WHITE) {
        this.render_screen_cell(x, y, 8, bg, fg);
        this.render_screen_cell(x + 1, y, 8, bg, fg);
        this.render_screen_cell(x + 2, y, 8, bg, fg);
        this.render_screen_cell(x, y + 1, 8, bg, fg);
        this.render_screen_cell(x + 2, y + 1, 8, bg, fg);
        this.render_screen_cell(x, y + 2, 8, bg, fg);
        this.render_screen_cell(x + 1, y + 2, 8, bg, fg);
        this.render_screen_cell(x + 2, y + 2, 8, bg, fg);
        this.render_screen_cell(x, y + 3, 8, bg, fg);
        this.render_screen_cell(x + 2, y + 3, 8, bg, fg);
        this.render_screen_cell(x, y + 4, 8, bg, fg);
        this.render_screen_cell(x + 1, y + 4, 8, bg, fg);
        this.render_screen_cell(x + 2, y + 4, 8, bg, fg);
    }

    _draw_9(x, y, bg = TextColor.BLACK, fg = TextColor.WHITE) {
        this.render_screen_cell(x, y, 9, bg, fg);
        this.render_screen_cell(x + 1, y, 9, bg, fg);
        this.render_screen_cell(x + 2, y, 9, bg, fg);
        this.render_screen_cell(x, y + 1, 9, bg, fg);
        this.render_screen_cell(x + 2, y + 1, 9, bg, fg);
        this.render_screen_cell(x, y + 2, 9, bg, fg);
        this.render_screen_cell(x + 1, y + 2, 9, bg, fg);
        this.render_screen_cell(x + 2, y + 2, 9, bg, fg);
        this.render_screen_cell(x + 2, y + 3, 9, bg, fg);
        this.render_screen_cell(x + 2, y + 4, 9, bg, fg);
    }

    _draw_0(x, y, bg = TextColor.BLACK, fg = TextColor.WHITE) {
        this.render_screen_cell(x, y, 0, bg, fg);
        this.render_screen_cell(x + 1, y, 0, bg, fg);
        this.render_screen_cell(x + 2, y, 0, bg, fg);
        this.render_screen_cell(x, y + 1, 0, bg, fg);
        this.render_screen_cell(x + 2, y + 1, 0, bg, fg);
        this.render_screen_cell(x, y + 2, 0, bg, fg);
        this.render_screen_cell(x + 2, y + 2, 0, bg, fg);
        this.render_screen_cell(x, y + 3, 0, bg, fg);
        this.render_screen_cell(x + 2, y + 3, 0, bg, fg);
        this.render_screen_cell(x, y + 4, 0, bg, fg);
        this.render_screen_cell(x + 1, y + 4, 0, bg, fg);
        this.render_screen_cell(x + 2, y + 4, 0, bg, fg);
    }

    render_screen_cell(x, y, value, bg, fg) {
        throw new Error("render_screen_cell must be implemented in a subclass of Pilot15View");
    }
}

export class Puzzle15BlocksView extends Puzzle15View {
    render_screen_cell(x, y, value, bg, fg) {
        this._screen.set_cell(x, y, "#", bg, fg);
    }
}

export class Puzzle15DigitsView extends Puzzle15View {
    _render_cell_value(x, y, value) {
        this._screen.set_cell(x, y, String(value), TextColor.WHITE, TextColor.BLACK);
    }
}
