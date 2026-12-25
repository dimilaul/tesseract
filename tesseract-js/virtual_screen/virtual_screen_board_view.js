// SPDX-License-Identifier: BSD-3-Clause
// Copyright (c) 2026, Dimi Laul

import { ModelChangedEvent } from "../event_queue.js";
import { TextColor } from "./text_color.js";
import { BoardStatus } from "../board_status.js";

/**
 * Generic ASCII-graphical representation of a 4D board
 */
export class VirtualScreenBoardView {
    constructor(
        board_controller,
        virtual_screen,
        cell_size = 1,
        cell_left_diag_span = 0,
        cell_right_diag_span = 0
    ) {
        this._screen = virtual_screen;
        this._cell_size = cell_size;
        this._cell_left_diag_span = cell_left_diag_span;
        this._cell_right_diag_span = cell_right_diag_span;
        this._board_controller = board_controller;
        this._event_queue = board_controller.get_event_queue();
        this._gap_x = this._cell_right_diag_span ? 0 : 1;
        this._gap_y = this._cell_left_diag_span ? 0 : 1;

        this._shift_x = 0;
        this._shift_y = 0;

        this._on_model_changed_listener = (event) => this._on_model_changed(event);
        if (this._event_queue !== null && this._event_queue !== undefined) {
            this._event_queue.subscribe(this._on_model_changed_listener);
        }

        this.clear();
    }

    set_shift_x(shift_x) {
        this._shift_x = shift_x;
    }

    set_shift_y(shift_y) {
        this._shift_y = shift_y;
    }

    _on_model_changed(event) {
        if (!(event instanceof ModelChangedEvent)) {
            return;
        }
        if (event.model !== null && event.model !== this._board_controller.get_board_model()) {
            return;
        }
        this.render();
    }

    clear() {
        this._screen.clear();
    }

    render() {
        this._render_board();
        this._screen.render();
    }

    is_legal(board_cmd) {
        return this._board_controller.is_legal(board_cmd);
    }

    process_command(board_cmd) {
        this._board_controller.process_command(board_cmd);
    }

    report_illegal_command(board_cmd) {
        // intentionally empty
    }

    get_screen() {
        return this._screen;
    }

    _render_board() {
        let bg = TextColor.BLACK;
        const status = this.get_board_model().get_status();
        if (status === BoardStatus.ILLEGAL_MOVE || status === BoardStatus.LOST) {
            bg = TextColor.RED;
        } else if (status === BoardStatus.SOLVED) {
            bg = TextColor.GREEN;
        }
        this._screen.clear(bg);
        this._render_board_frame();
        this._render_instructions(this._is_flat());
        this._render_speed_and_score();
    }

    _render_speed_and_score() {
        // to be implemented in subclasses
    }

    get_board_model() {
        return this._board_controller.get_board_model();
    }

    _square_size() {
        return (this._cell_size + 1) * this.get_board_model().get_size_x() + 1;
    }

    _square_height() {
        return (this._cell_size + 1) * this.get_board_model().get_size_y() + 1;
    }

    _get_corner_00() {
        const corner_00x =
            Math.max(0, this.get_board_model().get_size_t() - 1) *
                (this._cell_left_diag_span + this._square_size()) +
            1;
        const corner_00y = 1;
        return [corner_00x + this._shift_x, corner_00y + this._shift_y];
    }

    _render_board_frame() {
        const model = this._board_controller.get_board_model();
        for (let square_x = 0; square_x < model.get_size_z(); square_x++) {
            for (let square_y = 0; square_y < model.get_size_t(); square_y++) {
                const [square_corner_x, square_corner_y] = this._get_square_corner(square_x, square_y);
                this._render_board_square(square_x, square_y, square_corner_x, square_corner_y);
                if (square_y > 0 && this._cell_left_diag_span > 0 && !this._board_controller.is_flat()) {
                    this._render_board_left_diagonal(square_x, square_y, square_corner_x, square_corner_y);
                }
                if (square_x > 0 && this._cell_right_diag_span > 0 && !this._board_controller.is_flat()) {
                    this._render_board_right_diagonal(square_x, square_y, square_corner_x, square_corner_y);
                }
                for (let x = 0; x < model.get_size_x(); x++) {
                    for (let y = 0; y < model.get_size_y(); y++) {
                        const value_x_y_z_t = model.get_cell(x, y, square_x, square_y);
                        const screen_position_x = square_corner_x + x * (this._cell_size + 1);
                        const screen_position_y = square_corner_y + y * (this._cell_size + 1);
                        this._render_cell_value(
                            screen_position_x + 1,
                            screen_position_y + 1,
                            value_x_y_z_t,
                            x,
                            y,
                            square_x,
                            square_y
                        );
                    }
                }
            }
        }
    }

    static _grid_char(lx, ly, square_w, square_h, step_x, step_y) {
        const is_h_border = ly % step_y === 0;
        const is_v_border = lx % step_x === 0;
        if (!is_h_border && !is_v_border) {
            return " ";
        }
        if (is_h_border && !is_v_border) {
            return "─";
        }
        if (!is_h_border && is_v_border) {
            return "│";
        }
        const row_pos = ly === 0 ? 0 : ly === square_h - 1 ? 2 : 1;
        const col_pos = lx === 0 ? 0 : lx === square_w - 1 ? 2 : 1;
        const corners = [
            ["╭", "┬", "╮"],
            ["├", "┼", "┤"],
            ["╰", "┴", "╯"],
        ];
        return corners[row_pos][col_pos];
    }

    _render_board_square(square_i, square_j, corner_on_screen_x, corner_on_screen_y) {
        const step_x = this._cell_size + 1;
        const step_y = this._cell_size + 1;
        const square_w = this._square_size();
        const square_h = this._square_height();
        const screen_w = this._screen.get_width();
        const screen_h = this._screen.get_height();

        for (let ly = 0; ly < square_h; ly++) {
            const sy = corner_on_screen_y + ly;
            if (sy < 0 || sy >= screen_h) {
                continue;
            }
            for (let lx = 0; lx < square_w; lx++) {
                const sx = corner_on_screen_x + lx;
                if (sx < 0 || sx >= screen_w) {
                    continue;
                }
                const ch = VirtualScreenBoardView._grid_char(lx, ly, square_w, square_h, step_x, step_y);
                this._screen.set_cell(sx, sy, ch, TextColor.BLACK, TextColor.WHITE);
            }
        }
    }

    _render_board_left_diagonal(square_x, square_y, square_corner_x, square_corner_y) {
        const square_s = this._square_size();
        for (let i = 1; i < this._cell_left_diag_span + square_s; i++) {
            const diag_x = square_corner_x + i;
            const diag_y = square_corner_y - i;
            this._screen.set_cell(diag_x, diag_y, "/", TextColor.BLACK, TextColor.GRAY);
        }

        for (let i = 1; i < this._cell_left_diag_span + square_s; i++) {
            const diag_x = square_corner_x + square_s + i;
            const diag_y = square_corner_y + square_s - i - 1;
            this._screen.set_cell(diag_x, diag_y, "/", TextColor.BLACK, TextColor.GRAY);
        }

        for (let i = 0; i < this._cell_left_diag_span; i++) {
            const diag_x = square_corner_x + square_s + i + 1;
            const diag_y = square_corner_y - i - 1;
            this._screen.set_cell(diag_x, diag_y, "/", TextColor.BLACK, TextColor.GRAY);
        }
    }

    _render_board_right_diagonal(square_x, square_y, square_corner_x, square_corner_y) {
        const square_s = this._square_size();
        for (let i = 1; i < this._cell_right_diag_span + square_s; i++) {
            const diag_x = square_corner_x - i - 1;
            const diag_y = square_corner_y + square_s - i - 1;
            this._screen.set_cell(diag_x, diag_y, "\\", TextColor.BLACK, TextColor.GRAY);
        }

        for (let i = 1; i < this._cell_right_diag_span + square_s; i++) {
            const diag_x = square_corner_x + square_s - i;
            const diag_y = square_corner_y - i;
            this._screen.set_cell(diag_x, diag_y, "\\", TextColor.BLACK, TextColor.GRAY);
        }

        for (let i = 0; i < this._cell_right_diag_span; i++) {
            const diag_x = square_corner_x - i - 1;
            const diag_y = square_corner_y - i - 1;
            this._screen.set_cell(diag_x, diag_y, "\\", TextColor.BLACK, TextColor.GRAY);
        }
    }

    _is_flat() {
        return this._board_controller.is_flat();
    }

    _get_square_corner(square_x, square_y) {
        const [corner00x, corner00y] = this._get_corner_00();
        const square_w = this._square_size();
        const square_h = this._square_height();
        let square_corner_x = corner00x;
        let square_corner_y = corner00y;

        const left_diag_span = !this._is_flat() ? this._cell_left_diag_span : 0;
        const right_diag_span = !this._is_flat() ? this._cell_right_diag_span : 0;
        if ((this._cell_left_diag_span || this._cell_right_diag_span) && !this._is_flat()) {
            square_corner_x += square_x * (square_w + right_diag_span) - square_y * (square_w + left_diag_span);
            square_corner_y += square_y * (left_diag_span + square_h) + square_x * (right_diag_span + square_h);
        } else {
            square_corner_x += square_x * (square_w + 1);
            square_corner_y += square_y * (square_h + 1);
        }
        return [square_corner_x + this._shift_x, square_corner_y + this._shift_y];
    }

    print_on_screen(x, y, bg, fg, text) {
        for (let i = 0; i < text.length; i++) {
            this._screen.set_cell(x + i, y, text[i], bg, fg);
        }
    }

    _render_cell_value(screen_x, screen_y, value, x, y, z, t) {
        // to be implemented in subclasses
    }

    _render_instructions(is_flat) {
        // to be implemented in subclasses
    }

    is_4d() {
        return this.get_board_model().get_size_t() > 1 && this.get_board_model().get_size_z() > 1;
    }
}
