// SPDX-License-Identifier: BSD-3-Clause
// Copyright (c) 2026, Dimi Laul

import { BoardController } from "../board_controller.js";
import { BoardCommand } from "../board_command.js";
import { SnakeModel } from "./snake_model.js";

export class SnakeController extends BoardController {
    constructor(model) {
        super(model);
        this._next_move = BoardCommand.MOVE_RIGHT;
        this._move_timer = null;
    }

    is_timer_legal() {
        return true;
    }

    _start_move_timer() {
        this._move_timer = setTimeout(() => {
            this._move_timer = null;
            this.timer();
        }, this.get_timer_interval() * 1000);
        if (this._move_timer.unref) {
            this._move_timer.unref();
        }
    }

    start() {
        if (this._move_timer === null) {
            this._start_move_timer();
        }
    }

    is_move_legal(move) {
        this.start();
        if (
            (move === BoardCommand.MOVE_UPSQ || move === BoardCommand.MOVE_DOWNSQ) &&
            this.get_board_model().get_size_t() < 2
        ) {
            return false;
        }
        if (
            (move === BoardCommand.MOVE_LEFTSQ || move === BoardCommand.MOVE_RIGHTSQ) &&
            this.get_board_model().get_size_z() < 2
        ) {
            return false;
        }
        if (
            (move === BoardCommand.MOVE_UP || move === BoardCommand.MOVE_DOWN) &&
            this.get_board_model().get_size_y() < 2
        ) {
            return false;
        }
        if (
            (move === BoardCommand.MOVE_LEFT || move === BoardCommand.MOVE_RIGHT) &&
            this.get_board_model().get_size_x() < 2
        ) {
            return false;
        }

        const prev_move = this._board_model.get_move();
        // directly opposite move is not allowed
        if (
            (move === BoardCommand.MOVE_LEFT && prev_move === BoardCommand.MOVE_RIGHT) ||
            (move === BoardCommand.MOVE_RIGHT && prev_move === BoardCommand.MOVE_LEFT) ||
            (move === BoardCommand.MOVE_UP && prev_move === BoardCommand.MOVE_DOWN) ||
            (move === BoardCommand.MOVE_DOWN && prev_move === BoardCommand.MOVE_UP) ||
            (move === BoardCommand.MOVE_LEFTSQ && prev_move === BoardCommand.MOVE_RIGHTSQ) ||
            (move === BoardCommand.MOVE_RIGHTSQ && prev_move === BoardCommand.MOVE_LEFTSQ) ||
            (move === BoardCommand.MOVE_UPSQ && prev_move === BoardCommand.MOVE_DOWNSQ) ||
            (move === BoardCommand.MOVE_DOWNSQ && prev_move === BoardCommand.MOVE_UPSQ)
        ) {
            return false;
        }

        return true;
    }

    is_restart_legal() {
        return this._board_model.is_game_finished();
    }

    is_speed_control_command_legal(cmd) {
        if (cmd === BoardCommand.FASTER) {
            return this._board_model.get_speed() < SnakeModel.MAX_SPEED;
        }
        if (cmd === BoardCommand.SLOWER) {
            return this._board_model.get_speed() > 0;
        }
        return false;
    }

    timer() {
        let move = this._next_move;
        if (!this._board_model.allowed_move(move)) {
            move = this._board_model.get_move();
        }
        this._board_model.move(move);
        this.emit_model_changed();
        this._start_move_timer();
        return true;
    }

    move(move_cmd) {
        this.get_board_model().set_move(move_cmd);
        return true;
    }

    get_timer_interval() {
        if (this._board_model.get_speed()) {
            return 5.0 / this._board_model.get_speed();
        }
        return 100.0;
    }

    restart() {
        this._board_model.init(
            this._board_model.get_size_x(),
            this._board_model.get_size_y(),
            this._board_model.get_size_z(),
            this._board_model.get_size_t()
        );
        return true;
    }

    faster() {
        this._board_model.set_speed(this._board_model.get_speed() + 1);
        return true;
    }

    slower() {
        this._board_model.set_speed(this._board_model.get_speed() - 1);
        return true;
    }
}
