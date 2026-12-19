from tesseract.snake.snake_controller import SnakeController
from tesseract.snake.snake_model import SnakeModel
from tesseract.virtual_screen.snake.snake_view import SnakeView
from tesseract.virtual_screen.virtual_text_screen import VirtualTextScreen


def test_render_score_pads_zero_to_four_digits():
    model = SnakeModel(2, 2, 1, 1)
    screen = VirtualTextScreen(80, 73)
    view = SnakeView(SnakeController(model), screen)

    view._render_score()

    score = "".join(screen.get_cell(x, 1)[0] for x in range(60, 64))
    assert score == "0000"
