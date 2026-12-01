def test_board_screen_math_15():
    from tesseract.tui.pilot15 import Pilot15View

    pilot15_view = Pilot15View()

    assert pilot15_view._square_screen_width() == 7
    assert pilot15_view._square_screen_height() == 5
    assert pilot15_view._get_corner_00x() == 8
