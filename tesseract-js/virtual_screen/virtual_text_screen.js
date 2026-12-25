// SPDX-License-Identifier: BSD-3-Clause
// Copyright (c) 2026, Dimi Laul

import { EventQueue, ScreenUpdatedEvent } from "../event_queue.js";
import { TextColor } from "./text_color.js";

/**
 * Textual representation of the screen
 */
export class VirtualTextScreen {
    constructor(height, width) {
        this._height = height;
        this._width = width;
        this._screen_matrix = [];
        this._screen_event_queue = new EventQueue();
        this.clear();
    }

    get_event_queue() {
        return this._screen_event_queue;
    }

    clear(bg = TextColor.BLACK) {
        this._screen_matrix = Array.from({ length: this._height }, () =>
            Array.from({ length: this._width }, () => [" ", bg, TextColor.BLACK])
        );
    }

    render() {
        this._screen_event_queue.emit(new ScreenUpdatedEvent(this));
    }

    set_cell(x, y, c, bg_color, fg_color) {
        if (!Number.isInteger(x) || x < 0 || x >= this._width) {
            throw new Error(`cannot set x out of range: ${x}`);
        }
        if (!Number.isInteger(y) || y < 0 || y >= this._height) {
            throw new Error(`cannot set y out of range: ${y}`);
        }
        this._screen_matrix[y][x] = [c, bg_color, fg_color];
    }

    get_cell(x, y) {
        return this._screen_matrix[y][x];
    }

    get_height() {
        return this._height;
    }

    get_width() {
        return this._width;
    }
}
