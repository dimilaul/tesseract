import io
import re
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from tesseract.board_command import BoardCommand
from tesseract.board_model import BoardModel
from tesseract.tui import pilot15
from tesseract.tui.pilot15 import Pilot15Controller, Pilot15View
from tesseract.virtual_textual_screen import VirtualTextualScreen


class TestPilot15(unittest.TestCase):
    def test_board_model_dimension_getters(self):
        model = BoardModel(4, 3, 2, 5)
        self.assertEqual(model.get_width(), 4)
        self.assertEqual(model.get_height(), 3)
        self.assertEqual(model.get_size_z(), 2)
        self.assertEqual(model.get_size_t(), 5)

    def test_render_board_frame_draws_4x4_grid_of_4x4_squares(self):
        controller = Pilot15Controller()
        screen = VirtualTextualScreen(40, 80)
        view = Pilot15View(controller, screen)

        view.render()

        # Each 4x4 square with cell_width=2, cell_height=1 is 13 cols x 9 rows.
        # Gaps are cell_right_diag_span=2 horizontally, cell_left_diag_span=1 vertically.
        # Square (0, 0) starts at (0, 0)
        self.assertEqual(screen.get_cell(0, 0)[0], '╭')
        self.assertEqual(screen.get_cell(12, 0)[0], '╮')
        self.assertEqual(screen.get_cell(0, 8)[0], '╰')
        self.assertEqual(screen.get_cell(12, 8)[0], '╯')
        self.assertEqual(screen.get_cell(3, 2)[0], '┼')

        # Gap between square (0, 0) and (0, 1) is cols 13..14
        self.assertEqual(screen.get_cell(13, 0)[0], ' ')
        self.assertEqual(screen.get_cell(14, 0)[0], ' ')

        # Square (0, 1) starts at x=15, y=0
        self.assertEqual(screen.get_cell(15, 0)[0], '╭')
        self.assertEqual(screen.get_cell(27, 8)[0], '╯')

        # Gap row between square (0, 0) and (1, 0) is row 9
        self.assertEqual(screen.get_cell(0, 9)[0], ' ')

        # Square (1, 0) starts at x=0, y=10
        self.assertEqual(screen.get_cell(0, 10)[0], '╭')
        self.assertEqual(screen.get_cell(12, 18)[0], '╯')

        # Bottom-right square (3, 3) starts at x=45, y=30 and ends at x=57, y=38
        self.assertEqual(screen.get_cell(45, 30)[0], '╭')
        self.assertEqual(screen.get_cell(57, 38)[0], '╯')

    def test_main_renders_board_frame_on_startup(self):
        buf = io.StringIO()
        with patch.object(
            pilot15.KeyboardControl,
            "get_next_command_from_input",
            side_effect=[BoardCommand.NOP, StopIteration],
        ):
            with redirect_stdout(buf):
                with self.assertRaises(StopIteration):
                    pilot15.main()

        plain_output = re.sub(r"\x1b\[[0-9;]*[A-Za-z]", "", buf.getvalue())
        self.assertIn("╭──┬──┬──┬──╮", plain_output)
        self.assertIn("╰──┴──┴──┴──╯", plain_output)


if __name__ == "__main__":
    unittest.main()
