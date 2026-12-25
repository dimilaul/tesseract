// SPDX-License-Identifier: BSD-3-Clause
// Copyright (c) 2026, Dimi Laul

/** Base class for events dispatched through an EventQueue. */
export class Event {}

/** Event emitted when a BoardController changes its BoardModel. */
export class ModelChangedEvent extends Event {
    constructor(model = null) {
        super();
        this.model = model;
    }
}

/** Event emitted when a VirtualTextScreen is rendered. */
export class ScreenUpdatedEvent extends Event {
    constructor(screen = null) {
        super();
        this.screen = screen;
    }
}

/** FIFO event queue supporting listener subscriptions and sequential dispatch. */
export class EventQueue {
    constructor(auto_dispatch = true) {
        this._queue = [];
        this._listeners = [];
        this._auto_dispatch = auto_dispatch;
        this._dispatching = false;
    }

    set_auto_dispatch(auto_dispatch) {
        this._auto_dispatch = auto_dispatch;
    }

    subscribe(listener) {
        if (!this._listeners.includes(listener)) {
            this._listeners.push(listener);
        }
    }

    unsubscribe(listener) {
        const index = this._listeners.indexOf(listener);
        if (index !== -1) {
            this._listeners.splice(index, 1);
        }
    }

    emit(event) {
        this._queue.push(event);
        if (this._auto_dispatch && !this._dispatching) {
            this.process_events();
        }
    }

    process_events() {
        if (this._dispatching) {
            return;
        }
        this._dispatching = true;
        try {
            while (this._queue.length > 0) {
                const event = this._queue.shift();
                for (const listener of [...this._listeners]) {
                    listener(event);
                }
            }
        } finally {
            this._dispatching = false;
        }
    }

    is_empty() {
        return this._queue.length === 0;
    }

    get length() {
        return this._queue.length;
    }
}
