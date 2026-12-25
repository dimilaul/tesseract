// SPDX-License-Identifier: BSD-3-Clause
// Copyright (c) 2026, Dimi Laul

import { BoardModel } from "../board_model.js";
import { BoardStatus } from "../board_status.js";
import { BoardCommand } from "../board_command.js";

export class Puzzle15BoardModel extends BoardModel {
    static DEFAULT_NUMBER_OF_SHUFFLE_MOVES = 5;

    constructor(size_x = 2, size_y = 2, size_z = 2, size_t = 2) {
        super(size_x, size_y, size_z, size_t);
        this._number_of_shuffle_moves = Puzzle15BoardModel.DEFAULT_NUMBER_OF_SHUFFLE_MOVES;
        this._set_initial_array_values();
    }

    _initial_value(x, y, z, t) {
        return t * this._size_z * this._size_y * this._size_x + z * this._size_y * this._size_x + y * this._size_x + x + 1;
    }

    _set_initial_array_values() {
        for (let x = 0; x < this._size_x; x++) {
            for (let y = 0; y < this._size_y; y++) {
                for (let z = 0; z < this._size_z; z++) {
                    for (let t = 0; t < this._size_t; t++) {
                        const value = this._initial_value(x, y, z, t);
                        this.set_cell(x, y, z, t, value);
                    }
                }
            }
        }
        this._empty_cell_position = 15;
    }

    is_solved() {
        for (let x = 0; x < this._size_x; x++) {
            for (let y = 0; y < this._size_y; y++) {
                for (let z = 0; z < this._size_z; z++) {
                    for (let t = 0; t < this._size_t; t++) {
                        const expected_value = this._initial_value(x, y, z, t);
                        if (this.get_cell(x, y, z, t) !== expected_value) {
                            return false;
                        }
                    }
                }
            }
        }
        return true;
    }

    verify_and_report_solved() {
        if (this.is_solved()) {
            this.set_status(BoardStatus.SOLVED);
        } else {
            this.set_status(BoardStatus.GAMEPLAY);
        }
    }

    can_move_up() {
        const [, y, ,] = this.position_to_coordinates(this._empty_cell_position);
        return y < this._size_y - 1;
    }

    can_move_down() {
        const [, y, ,] = this.position_to_coordinates(this._empty_cell_position);
        return y > 0;
    }

    can_move_left() {
        const [x, , ,] = this.position_to_coordinates(this._empty_cell_position);
        return x < this._size_x - 1;
    }

    can_move_right() {
        const [x, , ,] = this.position_to_coordinates(this._empty_cell_position);
        return x > 0;
    }

    can_move_upsq() {
        const [, , , t] = this.position_to_coordinates(this._empty_cell_position);
        return t < this._size_t - 1;
    }

    can_move_downsq() {
        const [, , , t] = this.position_to_coordinates(this._empty_cell_position);
        return t > 0;
    }

    can_move_leftsq() {
        const [, , z,] = this.position_to_coordinates(this._empty_cell_position);
        return z < this._size_z - 1;
    }

    can_move_rightsq() {
        const [, , z,] = this.position_to_coordinates(this._empty_cell_position);
        return z > 0;
    }

    _switch_empty_position(new_empty_position) {
        this._array[this._empty_cell_position] = this._array[new_empty_position];
        this._array[new_empty_position] = 16;
        this._empty_cell_position = new_empty_position;
    }

    move_up() {
        let [x, y, z, t] = this.position_to_coordinates(this._empty_cell_position);
        y += 1;
        const new_empty_position = this.coordinates_to_position(x, y, z, t);
        this._switch_empty_position(new_empty_position);
    }

    move_down() {
        let [x, y, z, t] = this.position_to_coordinates(this._empty_cell_position);
        y -= 1;
        const new_empty_position = this.coordinates_to_position(x, y, z, t);
        this._switch_empty_position(new_empty_position);
    }

    move_left() {
        let [x, y, z, t] = this.position_to_coordinates(this._empty_cell_position);
        x += 1;
        const new_empty_position = this.coordinates_to_position(x, y, z, t);
        this._switch_empty_position(new_empty_position);
    }

    move_right() {
        let [x, y, z, t] = this.position_to_coordinates(this._empty_cell_position);
        x -= 1;
        const new_empty_position = this.coordinates_to_position(x, y, z, t);
        this._switch_empty_position(new_empty_position);
    }

    move_upsq() {
        let [x, y, z, t] = this.position_to_coordinates(this._empty_cell_position);
        t += 1;
        const new_empty_position = this.coordinates_to_position(x, y, z, t);
        this._switch_empty_position(new_empty_position);
    }

    move_downsq() {
        let [x, y, z, t] = this.position_to_coordinates(this._empty_cell_position);
        t -= 1;
        const new_empty_position = this.coordinates_to_position(x, y, z, t);
        this._switch_empty_position(new_empty_position);
    }

    move_leftsq() {
        let [x, y, z, t] = this.position_to_coordinates(this._empty_cell_position);
        z += 1;
        const new_empty_position = this.coordinates_to_position(x, y, z, t);
        this._switch_empty_position(new_empty_position);
    }

    move_rightsq() {
        let [x, y, z, t] = this.position_to_coordinates(this._empty_cell_position);
        z -= 1;
        const new_empty_position = this.coordinates_to_position(x, y, z, t);
        this._switch_empty_position(new_empty_position);
    }

    move(board_cmd) {
        if (board_cmd === BoardCommand.MOVE_LEFT) {
            this.move_left();
        } else if (board_cmd === BoardCommand.MOVE_RIGHT) {
            this.move_right();
        } else if (board_cmd === BoardCommand.MOVE_UP) {
            this.move_up();
        } else if (board_cmd === BoardCommand.MOVE_DOWN) {
            this.move_down();
        } else if (board_cmd === BoardCommand.MOVE_LEFTSQ) {
            this.move_leftsq();
        } else if (board_cmd === BoardCommand.MOVE_RIGHTSQ) {
            this.move_rightsq();
        } else if (board_cmd === BoardCommand.MOVE_UPSQ) {
            this.move_upsq();
        } else if (board_cmd === BoardCommand.MOVE_DOWNSQ) {
            this.move_downsq();
        }
        this.verify_and_report_solved();
    }

    allowed_move(board_cmd) {
        if (board_cmd === BoardCommand.MOVE_LEFT) {
            return this.can_move_left();
        } else if (board_cmd === BoardCommand.MOVE_RIGHT) {
            return this.can_move_right();
        } else if (board_cmd === BoardCommand.MOVE_UP) {
            return this.can_move_up();
        } else if (board_cmd === BoardCommand.MOVE_DOWN) {
            return this.can_move_down();
        } else if (board_cmd === BoardCommand.MOVE_LEFTSQ) {
            return this.can_move_leftsq();
        } else if (board_cmd === BoardCommand.MOVE_RIGHTSQ) {
            return this.can_move_rightsq();
        } else if (board_cmd === BoardCommand.MOVE_UPSQ) {
            return this.can_move_upsq();
        } else if (board_cmd === BoardCommand.MOVE_DOWNSQ) {
            return this.can_move_downsq();
        }
        return false;
    }

    _choose_random_command(rnd_num) {
        if (rnd_num === 0) {
            return BoardCommand.MOVE_UP;
        }
        if (rnd_num === 1) {
            return BoardCommand.MOVE_DOWN;
        }
        if (rnd_num === 2) {
            return BoardCommand.MOVE_LEFT;
        }
        if (rnd_num === 3) {
            return BoardCommand.MOVE_RIGHT;
        }
        if (rnd_num === 4) {
            return BoardCommand.MOVE_UPSQ;
        }
        if (rnd_num === 5) {
            return BoardCommand.MOVE_DOWNSQ;
        }
        if (rnd_num === 6) {
            return BoardCommand.MOVE_LEFTSQ;
        }
        if (rnd_num === 7) {
            return BoardCommand.MOVE_RIGHTSQ;
        }
        return BoardCommand.NOP;
    }

    shuffle() {
        for (let move = 0; move < this._number_of_shuffle_moves; move++) {
            const cmd = this._choose_random_command(Math.floor(Math.random() * 8));
            if (this.allowed_move(cmd)) {
                this.move(cmd);
            }
        }
    }

    order() {
        this._set_initial_array_values();
    }

    increase_shuffle_moves() {
        if (this._number_of_shuffle_moves < 300) {
            this._number_of_shuffle_moves *= 2;
        }
    }

    decrease_shuffle_moves() {
        if (this._number_of_shuffle_moves > 5) {
            this._number_of_shuffle_moves = Math.floor(this._number_of_shuffle_moves / 2);
        }
    }

    get_number_of_shuffle_moves() {
        return this._number_of_shuffle_moves;
    }

    neighbours_to_empty_position() {
        const neighbours = [];
        for (const neighbour of this._get_neighbour_positions(this._empty_cell_position)) {
            neighbours.push(this.position_to_coordinates(neighbour));
        }
    }

    is_neighbour_to_empty_cell(x, y, z, t) {
        const [x0, y0, z0, t0] = this.position_to_coordinates(this._empty_cell_position);
        return this.is_neighbour(x0, y0, z0, t0, x, y, z, t);
    }
}
