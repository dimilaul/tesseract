# SPDX-License-Identifier: BSD-3-Clause
# Copyright (c) 2026, Dimi Laul

from tesseract.virtual_screen.virtual_textual_screen import VirtualTextualScreen
from tesseract.board_command import BoardCommand
from tesseract.puzzle15.puzzle15_board_controller import Puzzle15BoardController
from tesseract.puzzle15.puzzle15_board_model_4d import Puzzle15BoardModel
from tesseract.virtual_screen.puzzle15.puzzle15_board_view import Puzzle15BlocksView, Puzzle15View

class Puzzle15OnVirtualScreen:
    def __init__(self, model: Puzzle15BoardModel, flat_view: bool = False):
        self._controller = Puzzle15BoardController(model)
        if flat_view:
            self._controller.reverse_flat_view()
        self._screen = VirtualTextualScreen(67, 80)
        self._view = Puzzle15BlocksView(self._controller, self._screen)

    def get_screen(self)->VirtualTextualScreen:
        return self._screen

    def get_controller(self)->Puzzle15BoardController:
        return self._controller

    def get_view(self)->Puzzle15View:
        return self._view

    def render_view(self):
        self._view.render()

    def process_command_by_controller(self, cmd: BoardCommand)->None:
        self._controller.process_command(cmd)

    