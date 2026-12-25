// SPDX-License-Identifier: BSD-3-Clause
// Copyright (c) 2026, Dimi Laul

import { BoardStatus } from "./board_status.js";
import { BoardCommand, BoardCommandSet } from "./board_command.js";
import { EventQueue, ModelChangedEvent } from "./event_queue.js";

const _SLEEP_BUFFER = new Int32Array(new SharedArrayBuffer(4));

function _sleep_seconds(seconds) {
    Atomics.wait(_SLEEP_BUFFER, 0, 0, Math.round(seconds * 1000));
}

/**
 * Manage the 4D TUI with arrows + WASD + shuffle + order
 */
export class BoardController {
    constructor(board_model) {
        this._board_model = board_model;
        this._flat_view = false;
        this._to_flip = false;
        this._model_event_queue = new EventQueue();
    }

    should_flip_command() {
        return this._to_flip;
    }

    is_flat() {
        return this._flat_view;
    }

    get_board_model() {
        return this._board_model;
    }

    get_event_queue() {
        return this._model_event_queue;
    }

    emit_model_changed() {
        this._model_event_queue.emit(new ModelChangedEvent(this._board_model));
    }

    _apply_command(board_cmd) {
        if (BoardCommandSet.MOVES.includes(board_cmd)) {
            if (this.should_flip_command()) {
                const reverse_board_cmd = this.flip_command(board_cmd);
                if (!this._board_model.allowed_move(reverse_board_cmd)) {
                    this._report_illegal_command(reverse_board_cmd);
                    return true;
                }
                board_cmd = reverse_board_cmd;
            }
        }

        if (BoardCommandSet.MOVES.includes(board_cmd)) {
            return this.move(board_cmd);
        }
        if (board_cmd === BoardCommand.FLAT_VIEW) {
            return this.reverse_flat_view();
        }
        if (board_cmd === BoardCommand.DECREASE_SHUFFLE) {
            return this.decrease_shuffle();
        }
        if (board_cmd === BoardCommand.INCREASE_SHUFFLE) {
            return this.increase_shuffle();
        }
        if (board_cmd === BoardCommand.MINUS_DIM) {
            return this.minus_dim();
        }
        if (board_cmd === BoardCommand.PLUS_DIM) {
            return this.plus_dim();
        }
        if (board_cmd === BoardCommand.TIMER) {
            return this.timer();
        }
        if (board_cmd === BoardCommand.REVERSE_CONTROLS) {
            return this.reverse_controls();
        }
        if (board_cmd === BoardCommand.SHUFFLE) {
            return this.shuffle();
        }
        if (board_cmd === BoardCommand.ORDER) {
            return this.order();
        }
        if (board_cmd === BoardCommand.RESTART) {
            return this.restart();
        }
        if (board_cmd === BoardCommand.FASTER) {
            return this.faster();
        }
        if (board_cmd === BoardCommand.SLOWER) {
            return this.slower();
        }
        if (board_cmd === BoardCommand.NOP) {
            return false;
        }
        return false;
    }

    _report_illegal_command(board_cmd) {
        this._board_model.set_status(BoardStatus.ILLEGAL_MOVE);
        this.emit_model_changed();
        _sleep_seconds(0.2);
        this._board_model.set_status(BoardStatus.GAMEPLAY);
        this.emit_model_changed();
    }

    _report_solved() {
        this._board_model.set_status(BoardStatus.SOLVED);
        this.emit_model_changed();
    }

    _report_gameplay() {
        this._board_model.set_status(BoardStatus.GAMEPLAY);
    }

    _report_lost() {
        this._board_model.set_status(BoardStatus.LOST);
    }

    process_command(board_cmd) {
        if (board_cmd === BoardCommand.NOP) {
            return;
        }
        if (this.is_legal(board_cmd)) {
            const apply_result = this._apply_command(board_cmd);
            if (!apply_result) {
                this._report_illegal_command(board_cmd);
            }
        } else {
            this._report_illegal_command(board_cmd);
        }
        this.emit_model_changed();
    }

    reverse_controls() {
        this._to_flip = !this._to_flip;
        return true;
    }

    flip_command(board_cmd) {
        if (board_cmd === BoardCommand.MOVE_UP) {
            return BoardCommand.MOVE_DOWN;
        } else if (board_cmd === BoardCommand.MOVE_DOWN) {
            return BoardCommand.MOVE_UP;
        } else if (board_cmd === BoardCommand.MOVE_LEFT) {
            return BoardCommand.MOVE_RIGHT;
        } else if (board_cmd === BoardCommand.MOVE_RIGHT) {
            return BoardCommand.MOVE_LEFT;
        } else if (board_cmd === BoardCommand.MOVE_UPSQ) {
            return BoardCommand.MOVE_DOWNSQ;
        } else if (board_cmd === BoardCommand.MOVE_DOWNSQ) {
            return BoardCommand.MOVE_UPSQ;
        } else if (board_cmd === BoardCommand.MOVE_LEFTSQ) {
            return BoardCommand.MOVE_RIGHTSQ;
        } else if (board_cmd === BoardCommand.MOVE_RIGHTSQ) {
            return BoardCommand.MOVE_LEFTSQ;
        } else {
            return board_cmd;
        }
    }

    move(move_cmd) {
        return false;
    }

    shuffle() {
        return false;
    }

    order() {
        return false;
    }

    timer() {
        return false;
    }

    minus_dim() {
        return false;
    }

    plus_dim() {
        return false;
    }

    increase_shuffle() {
        return false;
    }

    decrease_shuffle() {
        return false;
    }

    reverse_flat_view() {
        this._flat_view = !this._flat_view;
        return true;
    }

    restart() {
        return false;
    }

    faster() {
        return false;
    }

    slower() {
        return false;
    }

    is_move_legal(move) {
        return false;
    }

    is_timer_legal() {
        return false;
    }

    is_shuffle_command_legal(cmd) {
        return false;
    }

    is_reverse_control_legal(cmd) {
        return false;
    }

    is_dimension_control_legal(cmd) {
        return false;
    }

    is_restart_legal() {
        return false;
    }

    is_speed_control_command_legal(cmd) {
        return false;
    }

    is_legal(cmd) {
        if (cmd === BoardCommand.NOP) {
            return false;
        }
        if (BoardCommandSet.MOVES.includes(cmd)) {
            if (this.should_flip_command()) {
                cmd = this.flip_command(cmd);
            }
            return this.is_move_legal(cmd);
        }
        if (BoardCommandSet.SHUFFLES.includes(cmd)) {
            return this.is_shuffle_command_legal(cmd);
        }
        if (BoardCommandSet.DIM_CONTROLS.includes(cmd)) {
            return this.is_dimension_control_legal(cmd);
        }
        if (cmd === BoardCommand.REVERSE_CONTROLS) {
            return this.is_reverse_control_legal();
        }
        if (cmd === BoardCommand.FLAT_VIEW) {
            return true;
        }
        if (cmd === BoardCommand.TIMER) {
            return this.is_timer_legal();
        }
        if (cmd === BoardCommand.RESTART) {
            return this.is_restart_legal();
        }
        if (BoardCommandSet.SPEED_CONTROLS.includes(cmd)) {
            return this.is_speed_control_command_legal(cmd);
        }
        return false;
    }
}
