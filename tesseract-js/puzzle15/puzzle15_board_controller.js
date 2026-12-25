// SPDX-License-Identifier: BSD-3-Clause
// Copyright (c) 2026, Dimi Laul

import { BoardController } from "../board_controller.js";

export class Puzzle15BoardController extends BoardController {
    constructor(model) {
        super(model);
    }

    is_shuffle_command_legal(cmd) {
        return true;
    }

    is_move_legal(move) {
        return this._board_model.allowed_move(move);
    }

    increase_shuffle() {
        this._board_model.increase_shuffle_moves();
        return true;
    }

    decrease_shuffle() {
        this._board_model.decrease_shuffle_moves();
        return true;
    }

    order() {
        this._board_model.order();
        return true;
    }

    shuffle() {
        this._board_model.shuffle();
        return true;
    }

    move(cmd) {
        this._board_model.move(cmd);
        return true;
    }
}
