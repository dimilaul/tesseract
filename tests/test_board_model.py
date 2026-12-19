from tesseract.board_model import BoardModel


def test_position_coordinates_round_trip_for_2x3x4x5_board():
    model = BoardModel(2, 3, 4, 5)

    for position in range(2 * 3 * 4 * 5):
        coordinates = model.position_to_coordinates(position)
        assert model.coordinates_to_position(*coordinates) == position
