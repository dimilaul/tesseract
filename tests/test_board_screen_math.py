def test_board_screen_math_15():
    from tesseract.puzzle15.puzzle15_board_model import Puzzle15BoardModel
    from tesseract.puzzle15.puzzle15_board_controller import Puzzle15BoardController
    from tesseract.virtual_screen.puzzle15.puzzle15_board_view import Puzzle15View
    from tesseract.virtual_screen.virtual_textual_screen import VirtualTextualScreen

    screen = VirtualTextualScreen(70, 80)
    puzzle15_controller = Puzzle15BoardController(Puzzle15BoardModel())
    puzzle15_view = Puzzle15View(puzzle15_controller, screen)

    assert puzzle15_view._square_size() == 19
    assert puzzle15_view._get_corner_00() == (25, 1)

    assert puzzle15_view._get_square_corner(0, 0) == (25, 1)
    assert puzzle15_view._get_square_corner(0, 1) == (1, 25)
    assert puzzle15_view._get_square_corner(1, 0) == (47, 23)
    assert puzzle15_view._get_square_corner(1, 1) == (23, 47)
