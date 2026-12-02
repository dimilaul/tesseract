def test_board_screen_math_15():
    from tesseract.tui.pilot15 import Pilot15View

    pilot15_view = Pilot15View()

    assert pilot15_view._square_size() == 19
    assert pilot15_view._get_corner_00() == (25, 1)

    assert pilot15_view._get_square_corner(0, 0) == (25, 1)
    assert pilot15_view._get_square_corner(0, 1) == (1, 25)
    assert pilot15_view._get_square_corner(1, 0) == (47, 23)
    assert pilot15_view._get_square_corner(1, 1) == (23, 47)
