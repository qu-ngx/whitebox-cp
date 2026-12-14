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
    N, Y = NI(), NI()

    maxxed_bills = Y // 10000  # max 1e4 , 10000
    # print(maxxed_bills)

    # 10x + 5y + 1z = Y // 1000
    # x + y + z = N
    # 9x + 4y = Y // 1000 - N

    # 2000 x 2000 = 4000
    # 2 x 10^3

    for x in range(0, maxxed_bills + 1):
        for y in range(0, N - x + 1):
            if (x * 9) + (4 * y) == (Y // 1000) - N:
                print(x, y, N - (x + y))
                return

    print(-1, -1, -1)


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
