// SPDX-License-Identifier: BSD-3-Clause
// Copyright (c) 2026, Dimi Laul

import path from "node:path";
import { fileURLToPath } from "node:url";

import { BoardCommand } from "../../board_command.js";
import { SnakeController } from "../../snake/snake_controller.js";
import { SnakeModel } from "../../snake/snake_model.js";
import { SnakeView } from "../../virtual_screen/snake/snake_view.js";

import { TerminalScreenRenderer } from "../terminal_screen.js";
import { VirtualTextScreen } from "../../virtual_screen/virtual_text_screen.js";

import { KeyboardControl } from "../keyboard_control.js";

export class SnakeTui {
    constructor(dimensions) {
        this._size_x = 1;
        this._size_y = 1;
        this._size_z = 1;
        this._size_t = 1;
        if (dimensions.length > 4) {
            throw new Error("Accepting 0 to 4 dimensions");
        }
        if (dimensions.length > 0) {
            this._size_x = dimensions[0];
        }
        if (dimensions.length > 1) {
            this._size_y = dimensions[1];
        }
        if (dimensions.length > 2) {
            this._size_z = dimensions[2];
        }
        if (dimensions.length > 3) {
            this._size_t = dimensions[3];
        }
        this._model = new SnakeModel(this._size_x, this._size_y, this._size_z, this._size_t);
        this._controller = new SnakeController(this._model);
        this._screen = new VirtualTextScreen(80, 73);
        this._view = new SnakeView(this._controller, this._screen, 1, 2, 1);

        new TerminalScreenRenderer(this._screen);
        this._view.render();
    }

    async run() {
        this._controller.start();
        const keyboard_control = new KeyboardControl();
        while (true) {
            const cmd = await keyboard_control.get_next_command_from_input();
            if (cmd !== BoardCommand.NOP) {
                this._controller.process_command(cmd);
            }
        }
    }
}

export async function main() {
    const dimensions = process.argv.slice(2).map((x) => {
        if (!/^[+-]?\d+$/.test(x)) {
            throw new Error(`invalid literal for int(): '${x}'`);
        }
        return Number.parseInt(x, 10);
    });
    const snake_tui = new SnakeTui(dimensions);
    await snake_tui.run();
}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
    main();
}
