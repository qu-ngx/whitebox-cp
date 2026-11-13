
from math import *
import bisect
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
    arr = NList(N)
    mp = defaultdict(int)
    
    # (ai - aj) = 200 * k
    # (ai - aj) mod 2 = 0
    # ai = aj mod 200

    for ele in arr:
        remain = (ele % 200)
        mp[remain] += 1 

    # for ele, val in mp.items():
    #     print(ele, val)

    res = 0
    for ele in mp.values():
        res += (ele * (ele - 1) // 2)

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
