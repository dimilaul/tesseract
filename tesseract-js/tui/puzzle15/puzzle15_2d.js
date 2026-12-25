// SPDX-License-Identifier: BSD-3-Clause
// Copyright (c) 2026, Dimi Laul

import path from "node:path";
import { fileURLToPath } from "node:url";

import { TerminalScreenRenderer } from "../terminal_screen.js";
import { KeyboardControl } from "../keyboard_control.js";
import { BoardCommand } from "../../board_command.js";
import { Puzzle15OnVirtualScreen } from "../../virtual_screen/puzzle15/puzzle15_on_virtual_screen.js";
import { Puzzle15BoardModel2D } from "../../puzzle15/puzzle15_board_model_2d.js";

export async function main() {
    const model = new Puzzle15BoardModel2D();
    const puzzle15 = new Puzzle15OnVirtualScreen(model, true);
    new TerminalScreenRenderer(puzzle15.get_screen());
    puzzle15.render_view();

    const keyboard_control = new KeyboardControl(true);
    while (true) {
        const cmd = await keyboard_control.get_next_command_from_input();
        if (cmd !== BoardCommand.NOP) {
            puzzle15.process_command_by_controller(cmd);
        }
    }
}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
    main();
}
