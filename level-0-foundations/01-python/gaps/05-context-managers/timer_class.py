import time
from types import TracebackType
from typing import Self


class Timer:
    def __init__(self) -> None:
        self.start: float = 0

    def __enter__(self) -> Self:
        self.start = time.perf_counter()
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        tb: TracebackType | None,
    ) -> None:
        end: float = time.perf_counter()
        elapsed: float = end - self.start

        print(f"elapsed: {elapsed:.4f}s")
