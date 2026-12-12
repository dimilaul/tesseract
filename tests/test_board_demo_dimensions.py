from tesseract.board_command import BoardCommand
from tesseract.board_controller import BoardController
from tesseract.board_model import BoardModel
from tesseract.board_status import BoardStatus
from tesseract.puzzle15.puzzle15_board_controller import Puzzle15BoardController
from tesseract.puzzle15.puzzle15_board_model import Puzzle15BoardModel
from tesseract.tui.board_demo.board_demo_controller import BoardDemoController
from tesseract.tui.board_demo.board_demo_nop_model import BoardDemoNopModel
from tesseract.tui.board_demo.board_demo_nop_view import BoardDemoNopView
from tesseract.tui.keyboard_control import KeyboardControl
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
    assert controller.is_legal(BoardCommand.MOVE_UP) is False
    assert controller.is_legal(BoardCommand.MOVE_DOWN) is False

    controller.process_command(BoardCommand.MINUS_DIM)
    assert _model_dimensions(model) == (3, 1, 1, 1)
    assert controller._dimension_count() == 1

    controller.process_command(BoardCommand.MINUS_DIM)
    assert _model_dimensions(model) == (1, 1, 1, 1)
    assert controller._dimension_count() == 0
    assert controller.is_legal(BoardCommand.MINUS_DIM) is False
    assert controller.is_legal(BoardCommand.PLUS_DIM) is True

    controller.process_command(BoardCommand.MINUS_DIM)
    assert _model_dimensions(model) == (1, 1, 1, 1)

    controller.process_command(BoardCommand.PLUS_DIM)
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

    controller.process_command(BoardCommand.PLUS_DIM)
    assert _model_dimensions(model) == (3, 1, 1, 1)
    assert controller._dimension_count() == 1


def test_board_demo_stepping_to_zero_dimensions_renders_one_1x1_square():
    screen = VirtualTextualScreen(60, 60)
    model = BoardDemoNopModel(3, 3, 1, 1)
    controller = BoardDemoController(model)
    view = BoardDemoNopView(controller, screen)

    controller.process_command(BoardCommand.MINUS_DIM)
    controller.process_command(BoardCommand.MINUS_DIM)

    assert _model_dimensions(model) == (1, 1, 1, 1)
    assert controller._dimension_count() == 0

    rows = _rendered_rows(screen)
    non_blank_rows = [row.rstrip() for row in rows if row.strip()]
    assert non_blank_rows == [
        " ╭─╮",
        " │ │",
        " ╰─╯",
    ]


def test_plus_minus_dim_keyboard_mapping_and_controller_legality():
    keyboard = KeyboardControl()
    assert keyboard.parse_input(ord('p')) == BoardCommand.PLUS_DIM
    assert keyboard.parse_input(ord('P')) == BoardCommand.PLUS_DIM
    assert keyboard.parse_input(ord('m')) == BoardCommand.MINUS_DIM
    assert keyboard.parse_input(ord('M')) == BoardCommand.MINUS_DIM
    assert keyboard.parse_input(ord('+')) == BoardCommand.INCREASE_SHUFFLE
    assert keyboard.parse_input(ord('-')) == BoardCommand.DECREASE_SHUFFLE

    default_controller = BoardController(BoardModel(2, 2, 2, 2))
    assert default_controller.is_legal(BoardCommand.PLUS_DIM) is False
    assert default_controller.is_legal(BoardCommand.MINUS_DIM) is False

    puzzle15_controller = Puzzle15BoardController(Puzzle15BoardModel())
    assert puzzle15_controller.is_legal(BoardCommand.PLUS_DIM) is False
    assert puzzle15_controller.is_legal(BoardCommand.MINUS_DIM) is False


def test_board_demo_flat_view_toggles_like_puzzle15():
    screen = VirtualTextualScreen(60, 60)
    model = BoardDemoNopModel(3, 3, 3, 3)
    controller = BoardDemoController(model)
    view = BoardDemoNopView(
        controller,
        screen,
        cell_left_diag_span=5,
        cell_right_diag_span=3,
    )

    assert controller.is_legal(BoardCommand.FLAT_VIEW) is True
    assert controller.is_flat() is False

    view.render()
    non_flat_chars = {
        screen.get_cell(x, y)[0]
        for y in range(screen.get_height())
        for x in range(screen.get_width())
    }
    assert "/" in non_flat_chars
    assert "\\" in non_flat_chars
    assert view._get_square_corner(0, 0) == (25, 1)
    assert view._get_square_corner(0, 1) == (13, 13)
    assert view._get_square_corner(1, 0) == (35, 11)

    controller.process_command(BoardCommand.FLAT_VIEW)
    assert controller.is_flat() is True
    assert _model_dimensions(model) == (3, 3, 3, 3)
    assert model.get_status() == BoardStatus.INITIAL

    flat_chars = {
        screen.get_cell(x, y)[0]
        for y in range(screen.get_height())
        for x in range(screen.get_width())
    }
    assert "/" not in flat_chars
    assert "\\" not in flat_chars
    assert view._get_square_corner(0, 0) == (25, 1)
    assert view._get_square_corner(0, 1) == (25, 9)
    assert view._get_square_corner(1, 0) == (33, 1)

    controller.process_command(BoardCommand.FLAT_VIEW)
    assert controller.is_flat() is False
    toggled_back_chars = {
        screen.get_cell(x, y)[0]
        for y in range(screen.get_height())
        for x in range(screen.get_width())
    }
    assert "/" in toggled_back_chars
    assert "\\" in toggled_back_chars


def test_board_demo_dimensions_uses_puzzle15_diag_spans(monkeypatch):
    from tesseract.tui.board_demo import board_demo_dimensions

    captured_views = []
    original_view_cls = board_demo_dimensions.BoardDemoNopView

    class CapturingView(original_view_cls):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)
            captured_views.append(self)

    class StopLoop(Exception):
        pass

    monkeypatch.setattr(board_demo_dimensions, "BoardDemoNopView", CapturingView)
    monkeypatch.setattr(board_demo_dimensions, "TerminalScreenRenderer", lambda screen: None)
    monkeypatch.setattr(
        board_demo_dimensions.KeyboardControl,
        "get_next_command_from_input",
        lambda self: (_ for _ in ()).throw(StopLoop()),
    )

    try:
        board_demo_dimensions.main()
    except StopLoop:
        pass

    assert len(captured_views) == 1
    assert captured_views[0]._cell_left_diag_span == 5
    assert captured_views[0]._cell_right_diag_span == 3
