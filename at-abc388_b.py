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
    N, D = NI(), NI() # N snakes
    arr = []

    for _ in range(N):
        T, L = NI(), NI()
        arr.append([T * L, T])
        
    # Tn * (Ln + k)   , k <= D
    # Tn * Ln + k * Tn

    # 3 x (3 + 1)  = 12
    # 5 x (1 + 1) = 10
    # 2 x (4 + 1) = 10
    # 1 x (10 + 1) = 11

    # 3 x (3 + 2) = 15
    # 5 x (1 + 2) = 15
    # 2 x (4 + 2) = 12
    # 1 x (10 + 2) = 12
    k = 1

    while k <= D:
        maxxed = 0
        for TL, T in arr:
            maxxed = max(maxxed, TL + T * k)
        print(maxxed)
        k += 1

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
