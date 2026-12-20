import sys
from bisect import *
from collections import *
from collections import Counter, defaultdict, deque
from heapq import *
from math import *
from typing import Callable, Iterable, List, Optional, Tuple


def _tokens():
    data = sys.stdin.buffer
    for line in data:
        for tok in line.split():
            yield tok


_tok = _tokens()


def NI() -> int:
    return int(next(_tok))


def NS() -> str:
    return next(_tok).decode()


def NF() -> float:
    return float(next(_tok))


def NList(n: int) -> List[int]:
    return [NI() for _ in range(n)]


def NLINE(strip=True) -> str:
    s = sys.stdin.buffer.readline()
    if not s:
        raise StopIteration
    return s.decode().rstrip("\r\n") if strip else s.decode()


def solve_one():
    N = NI()
    arr = []

    for _ in range(N):
        arr.append(NI())

    for i in range(1, N - 1):
        # 1 2 3
        # i - 1 i i + 1
        # arr[i] / arr[i - 1] == arr[i + 1] / arr[i]
        # arr[i] ** 2 == arr[i - 1] * arr[i + 1]
        if (arr[i] ** 2 % 10**9) != (arr[i - 1] * arr[i + 1] % 10**9):
            print("No")
            return

    print("Yes")


def solve():
    MULTI_CASE = False
    if MULTI_CASE:
        T = NI()
        for _ in range(T):
            solve_one()
    else:
        solve_one()


if __name__ == "__main__":
    solve()
