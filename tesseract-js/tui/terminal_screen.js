// SPDX-License-Identifier: BSD-3-Clause
// Copyright (c) 2026, Dimi Laul

import { TerminalControl } from "./terminal_control.js";
import { ScreenRenderer } from "../screen_renderer.js";

export class TerminalScreenRenderer extends ScreenRenderer {
    constructor(screen) {
        super(screen);
        this._terminal_control = new TerminalControl();
        this.clear();
    }

    clear() {
        const screen_height = this._screen.get_height();
        for (let i = 0; i < screen_height; i++) {
            process.stdout.write("\n");
        }
    }

    render() {
        const height = this._screen.get_height();
        if (height > 0) {
            process.stdout.write(`${this._terminal_control.raise_lines(height)}\r`);
        }
        for (let y = 0; y < height; y++) {
            let screen_line = "";
            for (let x = 0; x < this._screen.get_width(); x++) {
                const [char, background, foreground] = this._screen.get_cell(x, y);
                screen_line += this._terminal_control.surround_in_background(
                    this._terminal_control.surround_in_foreground(char, foreground),
                    background
                );
            }
            process.stdout.write(`${screen_line}\n`);
        }
    }
}
