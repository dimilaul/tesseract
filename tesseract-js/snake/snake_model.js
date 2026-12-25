// SPDX-License-Identifier: BSD-3-Clause
// Copyright (c) 2026, Dimi Laul

import { BoardCommand } from "../board_command.js";
import { BoardModel } from "../board_model.js";
import { BoardStatus } from "../board_status.js";
import { SnakeCell } from "./snake_cell.js";

export class SnakeModel extends BoardModel {
    static MAX_SPEED = 40;

    constructor(size_x, size_y, size_z, size_t) {
        super(size_x, size_y, size_z, size_t);
        this.init(size_x, size_y, size_z, size_t);
    }

    init(size_x, size_y, size_z, size_t) {
        this._initialize_array();
        this._status = BoardStatus.INITIAL;
        this._snake_positions = [0];
        if (this._array.length > 0) {
            this._array[0] = SnakeCell.HEAD;
        }
        this._score = 0;
        this._move = BoardCommand.MOVE_RIGHT;
        this._food_position = 0;
        this._place_food();
        this._finished_game = false;
        this._speed = 6;
    }

    set_speed(speed) {
        this._speed = speed;
    }

    get_speed() {
        return this._speed;
    }

    is_game_finished() {
        return this._finished_game;
    }

    _place_food() {
        const non_snake_positions = [];
        for (let i = 0; i < this._array.length; i++) {
            if (this._array[i] === SnakeCell.EMPTY) {
                non_snake_positions.push(i);
            }
        }
        if (non_snake_positions.length === 0) {
            this._status = BoardStatus.SOLVED;
            this._finished_game = true;
            return;
        }
        const idx = Math.floor(Math.random() * non_snake_positions.length);
        this._food_position = non_snake_positions[idx];
        this._array[this._food_position] = SnakeCell.FOOD;
    }

    get_score() {
        return this._score;
    }

    set_move(move_cmd) {
        this._move = move_cmd;
    }

    move(move_cmd) {
        if (this._finished_game) {
            return;
        }
        this._move = move_cmd;
        const head_position = this._snake_positions[0];
        const head_position_coords = this.position_to_coordinates(head_position);
        const new_head_position_coords = [...head_position_coords];

        let coord_to_change = 0;
        let positive_move = true;
        let size_in_dir = 0;

        if (move_cmd === BoardCommand.MOVE_LEFT || move_cmd === BoardCommand.MOVE_RIGHT) {
            coord_to_change = 0;
            size_in_dir = this._size_x;
        } else if (move_cmd === BoardCommand.MOVE_UP || move_cmd === BoardCommand.MOVE_DOWN) {
            coord_to_change = 1;
            size_in_dir = this._size_y;
        } else if (move_cmd === BoardCommand.MOVE_LEFTSQ || move_cmd === BoardCommand.MOVE_RIGHTSQ) {
            coord_to_change = 2;
            size_in_dir = this._size_z;
        } else if (move_cmd === BoardCommand.MOVE_UPSQ || move_cmd === BoardCommand.MOVE_DOWNSQ) {
            coord_to_change = 3;
            size_in_dir = this._size_t;
        }

        if (
            move_cmd === BoardCommand.MOVE_LEFT ||
            move_cmd === BoardCommand.MOVE_UP ||
            move_cmd === BoardCommand.MOVE_LEFTSQ ||
            move_cmd === BoardCommand.MOVE_UPSQ
        ) {
            positive_move = false;
        }

        if (positive_move) {
            new_head_position_coords[coord_to_change] += 1;
            if (new_head_position_coords[coord_to_change] === size_in_dir) {
                new_head_position_coords[coord_to_change] = 0;
            }
        } else {
            new_head_position_coords[coord_to_change] -= 1;
            if (new_head_position_coords[coord_to_change] === -1) {
                new_head_position_coords[coord_to_change] = size_in_dir - 1;
            }
        }

        const new_head_position = this.coordinates_to_position(...new_head_position_coords);
        if (this._snake_positions.slice(0, -1).includes(new_head_position)) {
            this._crashed();
        } else {
            const leaving_position = this._snake_positions[this._snake_positions.length - 1];
            const ate = new_head_position === this._food_position;
            this._snake_positions.push(-1);
            this._status = BoardStatus.GAMEPLAY;
            for (let i = 0; i < this._snake_positions.length - 1; i++) {
                this._snake_positions[this._snake_positions.length - 1 - i] =
                    this._snake_positions[this._snake_positions.length - 1 - i - 1];
            }
            this._snake_positions[0] = new_head_position;
            this._array[new_head_position] = SnakeCell.HEAD;
            if (ate) {
                this._ate();
            } else {
                if (new_head_position !== leaving_position) {
                    this._array[leaving_position] = SnakeCell.EMPTY;
                }
                this._snake_positions = this._snake_positions.slice(0, -1);
            }
            if (this._snake_positions.length > 1) {
                this._array[head_position] = SnakeCell.TAIL;
            }
        }
    }

    _ate() {
        this._score += this._speed;
        this._status = BoardStatus.ATE;
        this._place_food();
    }

    _crashed() {
        this._status = BoardStatus.LOST;
        this._finished_game = true;
    }

    get_move() {
        return this._move;
    }
}
