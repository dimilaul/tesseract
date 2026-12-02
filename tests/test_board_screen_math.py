def test_board_screen_math_15():
    from tesseract.tui.pilot15 import Pilot15View

    pilot15_view = Pilot15View()

    assert pilot15_view._square_size() == 17
    assert pilot15_view._get_corner_00() == (21, 1)

    assert pilot15_view._get_square_corner(0, 0) == (21, 1)
    assert pilot15_view._get_square_corner(0, 1) == (1, 21)
    assert pilot15_view._get_square_corner(1, 0) == (43, 23)
    assert pilot15_view._get_square_corner(1, 1) == (23, 43)
