import bisect
import heapq
import math
import sys
from collections import Counter, defaultdict, deque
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


def NList(n) -> List[int]:
    return [NI() for _ in range(n)]


def NLINE(strip=True):
    s = sys.stdin.buffer.readline()
    if not s:
        raise StopIteration
    return s.decode().rstrip("\r\n")


INF = 10**18
MOD = 1_000_000_007


def solve_one():
    N = NI()
    checks = NLINE()
    curr = "R"
    mp = {}
    mp["R"] = "B"
    mp["B"] = "R"
    res = 0

    for ele in checks:
        if curr == ele:
            curr = mp[curr]
            continue
        else:
            res += 1
            curr = ele
            curr = mp[curr]

    print(res)


MULTI_CASE = True


def solve():
    if MULTI_CASE:
        T = NI()
        for _ in range(T):
            solve_one()
    else:
        solve_one()


if __name__ == "__main__":
    solve()
