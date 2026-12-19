import pytest

from tesseract.board_command import BoardCommand
from tesseract.board_status import BoardStatus
from tesseract.snake import snake_controller as snake_controller_module
from tesseract.snake.snake_cell import SnakeCell
from tesseract.snake.snake_controller import SnakeController
from tesseract.snake.snake_model import SnakeModel
from tesseract.tui.snake import snake as snake_tui_module


class FakeTimer:
    def __init__(self, interval, callback):
        self.interval = interval
        self.callback = callback
        self.daemon = False
        self.started = False
        self.active = False

    def start(self):
        self.started = True
        self.active = True

    def is_alive(self):
        return self.active

    def fire(self):
        self.active = False
        self.callback()


def test_move_legality_starts_timer_and_timer_callback_runs(monkeypatch):
    timers = []

    def create_timer(interval, callback):
        timer = FakeTimer(interval, callback)
        timers.append(timer)
        return timer

    monkeypatch.setattr(snake_controller_module, "Timer", create_timer)
    controller = SnakeController(SnakeModel(2, 2, 1, 1))
    moves = []
    events = []
    controller.get_board_model().move = lambda move: moves.append(move)
    controller.get_event_queue().subscribe(events.append)

    assert controller.is_move_legal(BoardCommand.MOVE_RIGHT)
    assert controller.is_move_legal(BoardCommand.MOVE_LEFT)
    assert len(timers) == 1
    assert timers[0].interval == 1.0
    assert timers[0].started
    assert timers[0].daemon

    timers[0].fire()
    assert moves == [BoardCommand.MOVE_RIGHT]
    assert len(events) == 1
    assert events[0].model is controller.get_board_model()
    assert len(timers) == 2
    assert timers[1].interval == 1.0
    assert timers[1].started


def test_start_starts_timer_without_a_move(monkeypatch):
    timers = []

    def create_timer(interval, callback):
        timer = FakeTimer(interval, callback)
        timers.append(timer)
        return timer

    monkeypatch.setattr(snake_controller_module, "Timer", create_timer)
    controller = SnakeController(SnakeModel(2, 2, 1, 1))

    controller.start()
    controller.start()

    assert len(timers) == 1
    assert timers[0].started


def test_snake_tui_starts_controller_before_waiting_for_input(monkeypatch):
    class StopInput(Exception):
        pass

    class TrackingController:
        started = False

        def start(self):
            self.started = True

    class Keyboard:
        def get_next_command_from_input(self):
            raise StopInput

    controller = TrackingController()
    tui = snake_tui_module.SnakeTui.__new__(snake_tui_module.SnakeTui)
    tui._controller = controller
    monkeypatch.setattr(snake_tui_module, "KeyboardControl", Keyboard)

    with pytest.raises(StopInput):
        tui.run()

    assert controller.started


def test_restart_resets_lost_model_in_place():
    model = SnakeModel(3, 2, 1, 1)
    controller = SnakeController(model)
    model._array[1] = SnakeCell.TAIL.value
    model._snake_positions.append(1)
    model._crashed()

    controller.process_command(BoardCommand.RESTART)

    assert controller.get_board_model() is model
    assert model.get_status() is BoardStatus.INITIAL
    assert not model.is_game_finished()
    assert model.get_score() == 0
    assert model._snake_positions == [0]
    assert model._array[0] == SnakeCell.HEAD.value
    assert sum(value == SnakeCell.HEAD.value for value in model._array) == 1
    assert sum(value == SnakeCell.TAIL.value for value in model._array) == 0
    assert sum(value == SnakeCell.FOOD.value for value in model._array) == 1
