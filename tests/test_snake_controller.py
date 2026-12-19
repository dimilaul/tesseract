from tesseract.board_command import BoardCommand
from tesseract.snake import snake_controller as snake_controller_module
from tesseract.snake.snake_controller import SnakeController
from tesseract.snake.snake_model import SnakeModel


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
