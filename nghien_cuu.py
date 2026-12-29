"""Nghiên cứu mở rộng: so sánh build_prefix tự viết và itertools.accumulate(..., initial=0)."""
from itertools import accumulate
import random
import timeit
from san_luong import build_prefix


def build_prefix_accumulate(output):
    return list(accumulate(output, initial=0))


def main():
    rng = random.Random(22)
    for n in (10000, 100000, 1000000):
        output = [rng.randint(0, 400) for _ in range(n)]
        t_manual = timeit.timeit(lambda: build_prefix(output), number=1) * 1000
        t_acc = timeit.timeit(lambda: build_prefix_accumulate(output), number=1) * 1000
        assert build_prefix(output) == build_prefix_accumulate(output)
        print(f"n={n} | manual: {t_manual:.2f} ms | accumulate: {t_acc:.2f} ms")


if __name__ == "__main__":
    main()
