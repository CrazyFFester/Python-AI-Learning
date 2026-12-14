import time
from collections.abc import Iterator
from contextlib import contextmanager, suppress


@contextmanager
def timer() -> Iterator[None]:
    start: float = time.perf_counter()
    try:
        yield
    finally:
        end: float = time.perf_counter()
        elapsed: float = end - start
        print(f"elapsed: {elapsed:.4f}s")


if __name__ == "__main__":
    with timer():
        print(sum(range(10**6)))
    print()
    with suppress(ZeroDivisionError), timer():
        1 / 0
