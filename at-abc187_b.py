from math import *
from bisect import *
from heapq import *
from collections import *
from collections import Counter, defaultdict, deque
from typing import Callable, Iterable, List, Optional, Tuple
import sys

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
        arr.append([NI(), NI()])

    res = 0

    # x1, y1
    # x2, y2

    # y = ax + b
    # y1 = ax1 + b
    # y2 = ax2 + b
    # y1 - y2 = ax1 - ax2
    # y1 - y2 = a(x1 - x2)
    # a = (y1 - y2) / (x1 - x2)

    for i in range(1, N):
        for j in range(i):
            x1, y1 = arr[i]
            x2, y2 = arr[j]
            slope  = (y1 - y2) / (x1 - x2)
            if -1 <= slope  and slope <= 1:
                res += 1

    print(res)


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
