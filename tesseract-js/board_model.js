// SPDX-License-Identifier: BSD-3-Clause
// Copyright (c) 2026, Dimi Laul

import { BoardStatus } from "./board_status.js";

/**
 * Generic 4D model of a board as a linear int array with tensor representation of the content
 */
export class BoardModel {
    empty_array() {
        return new Array(this._size_x * this._size_y * this._size_z * this._size_t).fill(0);
    }

    _initialize_array() {
        this._array = this.empty_array();
    }

    constructor(size_x, size_y, size_z, size_t) {
        this._size_x = size_x;
        this._size_y = size_y;
        this._size_z = size_z;
        this._size_t = size_t;
        this._initialize_array();
        this._status = BoardStatus.INITIAL;
    }

    get_size_x() {
        return this._size_x;
    }

    get_size_y() {
        return this._size_y;
    }

    get_size_z() {
        return this._size_z;
    }

    get_size_t() {
        return this._size_t;
    }

    set_status(status) {
        this._status = status;
    }

    get_status() {
        return this._status;
    }

    position_to_coordinates(position) {
        const square_size = this._size_x * this._size_y;
        const square_position = Math.floor(position / square_size);
        const inside_square_position = position % square_size;

        const x = inside_square_position % this._size_x;
        const y = Math.floor(inside_square_position / this._size_x);

        const z = square_position % this._size_z;
        const t = Math.floor(square_position / this._size_z);

        return [x, y, z, t];
    }

    coordinates_to_position(x, y, z, t) {
        const square_position = t * this._size_z + z;
        const position_inside_square = y * this._size_x + x;
        return square_position * this._size_x * this._size_y + position_inside_square;
    }

    set_cell(x, y, z, t, value) {
        const position = this.coordinates_to_position(x, y, z, t);
        this._array[position] = value;
    }

    get_cell(x, y, z, t) {
        const position = this.coordinates_to_position(x, y, z, t);
        return this._array[position];
    }

    is_neighbour(x0, y0, z0, t0, x, y, z, t) {
        return Math.abs(x - x0) + Math.abs(y - y0) + Math.abs(z - z0) + Math.abs(t - t0) === 1;
    }

    _get_neighbour_positions(the_position) {
        const [x0, y0, z0, t0] = this.position_to_coordinates(the_position);
        const neighbours = [];
        for (let position = 0; position < this._array.length; position++) {
            if (position === the_position) {
                continue;
            }
            const [x, y, z, t] = this.position_to_coordinates(position);
            if (this.are_neighbours(x0, y0, z0, t0, x, y, z, t)) {
                neighbours.push(position);
            }
        }
        return neighbours;
    }

    allowed_move(move) {
        return false;
    }
}
