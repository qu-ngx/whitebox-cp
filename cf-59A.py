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
    word = NLINE()
    N = len(word)
    up = down = 0

    for e in word:
        if e.isupper():
            up += 1
        else:
            down += 1

    if up > down:
        print(word.upper())
    else:
        print(word.lower())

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
