// SPDX-License-Identifier: BSD-3-Clause
// Copyright (c) 2026, Dimi Laul

import { ScreenUpdatedEvent } from "./event_queue.js";

/** Base renderer listening to ScreenUpdatedEvent on a screen event queue. */
export class ScreenRenderer {
    constructor(screen) {
        this._screen = screen;
        this._event_queue = screen.get_event_queue();
        this._on_screen_updated_listener = (event) => this._on_screen_updated(event);
        if (this._event_queue !== null && this._event_queue !== undefined) {
            this._event_queue.subscribe(this._on_screen_updated_listener);
        }
    }

    _on_screen_updated(event) {
        if (!(event instanceof ScreenUpdatedEvent)) {
            return;
        }
        if (event.screen !== null && event.screen !== this._screen) {
            return;
        }
        this.render();
    }

    get_screen() {
        return this._screen;
    }

    get_event_queue() {
        return this._event_queue;
    }

    clear() {
        throw new Error("Subclasses must implement the clear method.");
    }

    render() {
        throw new Error("Subclasses must implement the render method.");
    }
}
