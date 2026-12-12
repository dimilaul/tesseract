from tesseract.board_command import BoardCommand
from tesseract.tui.board_demo.board_demo_controller import BoardDemoController
from tesseract.tui.board_demo.board_demo_nop_model import BoardDemoNopModel
from tesseract.tui.board_demo.board_demo_nop_view import BoardDemoNopView
from tesseract.virtual_screen.textual_color import TextualColor
from tesseract.virtual_screen.virtual_textual_screen import VirtualTextualScreen


def _model_dimensions(model: BoardDemoNopModel) -> tuple[int, int, int, int]:
    return (
        model.get_size_x(),
        model.get_size_y(),
        model.get_size_z(),
        model.get_size_t(),
    )


def _rendered_rows(screen: VirtualTextualScreen) -> list[str]:
    return [
        "".join(screen.get_cell(x, y)[0] for x in range(screen.get_width()))
        for y in range(screen.get_height())
    ]


def test_board_demo_allows_zero_dimensions_with_1x1x1x1_model():
    model = BoardDemoNopModel(3, 3, 1, 1)
    controller = BoardDemoController(model)

    assert controller._dimension_count() == 2

    controller.process_command(BoardCommand.MOVE_DOWN)
    assert _model_dimensions(model) == (3, 1, 1, 1)
    assert controller._dimension_count() == 1

    controller.process_command(BoardCommand.MOVE_DOWN)
    assert _model_dimensions(model) == (1, 1, 1, 1)
    assert controller._dimension_count() == 0
    assert controller.is_legal(BoardCommand.MOVE_DOWN) is False
    assert controller.is_legal(BoardCommand.MOVE_UP) is True

    controller.process_command(BoardCommand.MOVE_DOWN)
    assert _model_dimensions(model) == (1, 1, 1, 1)

    controller.process_command(BoardCommand.MOVE_UP)
    assert _model_dimensions(model) == (3, 1, 1, 1)
    assert controller._dimension_count() == 1


def test_board_demo_zero_dimensions_initial_model_draws_single_cell():
    screen = VirtualTextualScreen(10, 10)
    model = BoardDemoNopModel(1, 1, 1, 1)
    controller = BoardDemoController(model)
    view = BoardDemoNopView(controller, screen)

    assert controller._dimension_count() == 0
    view.render()

    assert view._square_size() == 3
    assert view._square_height() == 3

    expected_box = {
        (1, 1): "╭", (2, 1): "─", (3, 1): "╮",
        (1, 2): "│", (2, 2): " ", (3, 2): "│",
        (1, 3): "╰", (2, 3): "─", (3, 3): "╯",
    }

    for y in range(screen.get_height()):
        for x in range(screen.get_width()):
            ch, bg, fg = screen.get_cell(x, y)
            if (x, y) in expected_box:
                assert ch == expected_box[(x, y)]
                assert bg == TextualColor.BLACK
                assert fg == TextualColor.WHITE
            else:
                assert ch == " "

    rows = _rendered_rows(screen)
    assert rows[1][1:4] == "╭─╮"
    assert rows[2][1:4] == "│ │"
    assert rows[3][1:4] == "╰─╯"

    controller.process_command(BoardCommand.MOVE_UP)
    assert _model_dimensions(model) == (3, 1, 1, 1)
    assert controller._dimension_count() == 1


def test_board_demo_stepping_to_zero_dimensions_renders_one_1x1_square():
    screen = VirtualTextualScreen(60, 60)
    model = BoardDemoNopModel(3, 3, 1, 1)
    controller = BoardDemoController(model)
    view = BoardDemoNopView(controller, screen)

    controller.process_command(BoardCommand.MOVE_DOWN)
    controller.process_command(BoardCommand.MOVE_DOWN)

    assert _model_dimensions(model) == (1, 1, 1, 1)
    assert controller._dimension_count() == 0

    rows = _rendered_rows(screen)
    non_blank_rows = [row.rstrip() for row in rows if row.strip()]
    assert non_blank_rows == [
        " ╭─╮",
        " │ │",
        " ╰─╯",
    ]
