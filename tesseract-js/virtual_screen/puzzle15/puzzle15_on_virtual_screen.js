// SPDX-License-Identifier: BSD-3-Clause
// Copyright (c) 2026, Dimi Laul

import { VirtualTextScreen } from "../virtual_text_screen.js";
import { Puzzle15BoardController } from "../../puzzle15/puzzle15_board_controller.js";
import { Puzzle15BlocksView } from "./puzzle15_board_view.js";

export class Puzzle15OnVirtualScreen {
    constructor(model, flat_view = false) {
        this._controller = new Puzzle15BoardController(model);
        if (flat_view) {
            this._controller.reverse_flat_view();
        }
        this._screen = new VirtualTextScreen(67, 80);
        this._view = new Puzzle15BlocksView(this._controller, this._screen);
    }

    get_screen() {
        return this._screen;
    }

    get_controller() {
        return this._controller;
    }

    get_view() {
        return this._view;
    }

    render_view() {
        this._view.render();
    }

    process_command_by_controller(cmd) {
        this._controller.process_command(cmd);
    }
}
