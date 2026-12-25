// SPDX-License-Identifier: BSD-3-Clause
// Copyright (c) 2026, Dimi Laul

import { SnakeCell } from "../../snake/snake_cell.js";
import { TextColor } from "../text_color.js";
import { VirtualScreenBoardView } from "../virtual_screen_board_view.js";

export class SnakeView extends VirtualScreenBoardView {
    constructor(
        board_controller,
        virtual_screen,
        cell_size = 1,
        cell_left_diag_span = 2,
        cell_right_diag_span = 1
    ) {
        super(
            board_controller,
            virtual_screen,
            cell_size,
            cell_left_diag_span,
            cell_right_diag_span
        );
        if (this.get_board_model().get_size_t() === 1) {
            this._shift_y = 10;
        }
        if (this.get_board_model().get_size_z() === 1) {
            this._shift_x = 10;
        }
    }

    _render_cell_value(screen_x, screen_y, value, x, y, z, t) {
        const bg = TextColor.BLACK;
        let fg = TextColor.WHITE;
        let symbol = " ";
        if (value === SnakeCell.HEAD) {
            fg = TextColor.ORANGE;
            symbol = "%";
        } else if (value === SnakeCell.TAIL) {
            fg = TextColor.ORANGE;
            symbol = "#";
        } else if (value === SnakeCell.FOOD) {
            fg = TextColor.YELLOW;
            symbol = "@";
        }
        this._screen.set_cell(screen_x, screen_y, symbol, bg, fg);
    }

    _render_instructions(is_flat) {
        if (this.is_4d()) {
            this.print_on_screen(1,  5, TextColor.BLACK, TextColor.GREEN, "Use WASD keys");
            this.print_on_screen(1,  6, TextColor.BLACK, TextColor.GREEN, "to move the pieces");
            this.print_on_screen(1,  7, TextColor.BLACK, TextColor.GREEN, "from square");
            this.print_on_screen(1,  8, TextColor.BLACK, TextColor.GREEN, "to square");

            if (is_flat) {
                this.print_on_screen(1, 12, TextColor.BLACK, TextColor.GREEN, "     W     ");
                this.print_on_screen(1, 13, TextColor.BLACK, TextColor.GREEN, "           ");
                this.print_on_screen(1, 14, TextColor.BLACK, TextColor.GREEN, " A       D ");
                this.print_on_screen(1, 15, TextColor.BLACK, TextColor.GREEN, "           ");
                this.print_on_screen(1, 16, TextColor.BLACK, TextColor.GREEN, "     S     ");
            } else {
                this.print_on_screen(1, 12, TextColor.BLACK, TextColor.GREEN, "A    W     ");
                this.print_on_screen(1, 13, TextColor.BLACK, TextColor.GREEN, " \\  /       ");
                this.print_on_screen(1, 14, TextColor.BLACK, TextColor.GREEN, "  \\/        ");
                this.print_on_screen(1, 15, TextColor.BLACK, TextColor.GREEN, "  /\\        ");
                this.print_on_screen(1, 16, TextColor.BLACK, TextColor.GREEN, " /  \\       ");
                this.print_on_screen(1, 17, TextColor.BLACK, TextColor.GREEN, "S    D     ");
            }
        }
    }

    _render_speed_and_score() {
        const score = String(this.get_board_model().get_score()).padStart(5, "0");
        const score_string = `SCORE ${score}`;
        this.print_on_screen(60, 1, TextColor.BLACK, TextColor.CYAN, score_string);

        const speed = String(this.get_board_model().get_speed()).padStart(2, "0");
        const speed_string = `SPEED    ${speed}`;
        this.print_on_screen(60, 3, TextColor.BLACK, TextColor.CYAN, speed_string);
    }
}
