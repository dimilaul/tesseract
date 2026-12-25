// SPDX-License-Identifier: BSD-3-Clause
// Copyright (c) 2026, Dimi Laul

import { BoardCommand } from "../board_command.js";

export class KeyboardControl {
    constructor(to_shuffle = false) {
        this._to_shuffle = to_shuffle;
        this._char_queue = [];
        this._waiters = [];
        this._initialized = false;
        this._was_raw = false;
        this._on_data = (chunk) => {
            const text = chunk.toString("utf8");
            for (const ch of text) {
                if (ch.charCodeAt(0) === 3) {
                    this._restore_terminal();
                    process.exit(130);
                }
                if (this._waiters.length > 0) {
                    const resolve = this._waiters.shift();
                    resolve(ch);
                } else {
                    this._char_queue.push(ch);
                }
            }
        };
        this._on_exit = () => {
            this._restore_terminal();
        };
    }

    _ensure_stdin_ready() {
        if (this._initialized) {
            return;
        }
        this._initialized = true;
        if (process.stdin.isTTY) {
            this._was_raw = Boolean(process.stdin.isRaw);
            process.stdin.setRawMode(true);
        }
        process.stdin.resume();
        process.stdin.on("data", this._on_data);
        process.on("exit", this._on_exit);
    }

    _restore_terminal() {
        if (process.stdin.isTTY) {
            process.stdin.setRawMode(this._was_raw);
        }
    }

    getch() {
        this._ensure_stdin_ready();
        if (this._char_queue.length > 0) {
            return Promise.resolve(this._char_queue.shift());
        }
        return new Promise((resolve) => {
            this._waiters.push(resolve);
        });
    }

    parse_input(inp) {
        let cmd = BoardCommand.NOP;
        if (inp === 65) {
            cmd = BoardCommand.MOVE_UP;
        } else if (inp === 66) {
            cmd = BoardCommand.MOVE_DOWN;
        } else if (inp === 67) {
            cmd = BoardCommand.MOVE_RIGHT;
        } else if (inp === 68) {
            cmd = BoardCommand.MOVE_LEFT;
        } else if (inp === "w".charCodeAt(0) || inp === "W".charCodeAt(0)) {
            cmd = BoardCommand.MOVE_UPSQ;
        } else if (inp === "s".charCodeAt(0) || inp === "S".charCodeAt(0)) {
            cmd = BoardCommand.MOVE_DOWNSQ;
        } else if (inp === "d".charCodeAt(0) || inp === "D".charCodeAt(0)) {
            cmd = BoardCommand.MOVE_RIGHTSQ;
        } else if (inp === "a".charCodeAt(0) || inp === "A".charCodeAt(0)) {
            cmd = BoardCommand.MOVE_LEFTSQ;
        } else if (inp === 10 || inp === 13 || inp === " ".charCodeAt(0)) {
            if (this._to_shuffle) {
                cmd = BoardCommand.SHUFFLE;
            } else {
                cmd = BoardCommand.RESTART;
            }
        } else if (inp === "o".charCodeAt(0) || inp === "O".charCodeAt(0)) {
            cmd = BoardCommand.ORDER;
        } else if (inp === "r".charCodeAt(0) || inp === "R".charCodeAt(0)) {
            cmd = BoardCommand.REVERSE_CONTROLS;
        } else if (inp === "t".charCodeAt(0) || inp === "T".charCodeAt(0)) {
            cmd = BoardCommand.TIMER;
        } else if (inp === "f".charCodeAt(0) || inp === "F".charCodeAt(0)) {
            cmd = BoardCommand.FLAT_VIEW;
        } else if (inp === "+".charCodeAt(0)) {
            if (this._to_shuffle) {
                cmd = BoardCommand.INCREASE_SHUFFLE;
            } else {
                cmd = BoardCommand.FASTER;
            }
        } else if (inp === "-".charCodeAt(0)) {
            if (this._to_shuffle) {
                cmd = BoardCommand.DECREASE_SHUFFLE;
            } else {
                cmd = BoardCommand.SLOWER;
            }
        } else if (inp === "p".charCodeAt(0) || inp === "P".charCodeAt(0)) {
            cmd = BoardCommand.PLUS_DIM;
        } else if (inp === "m".charCodeAt(0) || inp === "M".charCodeAt(0)) {
            cmd = BoardCommand.MINUS_DIM;
        }
        return cmd;
    }

    async get_next_command_from_input() {
        while (true) {
            const c = await this.getch();
            const code = c.charCodeAt(0);
            if (code === 91 || code === 27) {
                continue;
            }
            const cmd = this.parse_input(code);
            return cmd;
        }
    }
}
