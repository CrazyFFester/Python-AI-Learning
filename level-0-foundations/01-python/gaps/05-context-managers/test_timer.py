import time
from collections.abc import Iterator
from contextlib import suppress

import pytest

from timer_contextlib import timer


@pytest.fixture
def fake_clock(monkeypatch) -> None:
    values: Iterator[float] = iter([10.0, 11.5])
    monkeypatch.setattr(time, "perf_counter", values.__next__)


class TestTimer:
    def test_prints_elapsed(self, fake_clock, capsys) -> None:
        with timer():
            pass
        assert capsys.readouterr().out == "elapsed: 1.5000s\n"

    def test_prints_elapsed_on_exception(self, fake_clock, capsys) -> None:
        with pytest.raises(ZeroDivisionError), timer():
            1 / 0  # noqa: B018

        assert capsys.readouterr().out == "elapsed: 1.5000s\n"

    def test_prints_elapsed_when_suppressed(self, fake_clock, capsys) -> None:
        with suppress(ZeroDivisionError), timer():
            1 / 0  # noqa: B018

        assert capsys.readouterr().out == "elapsed: 1.5000s\n"
