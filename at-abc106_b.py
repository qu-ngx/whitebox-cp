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
    visited = [0] * 201
    N = NI()
    count = 0
    
    for num in range(1, N + 1):
        if num % 2 == 1:
            divisors = 0
            visited = [0] * 201
            for i in range(1, (num + 1) // 2):
                if num % i ==  0:
                    if not (visited[i] and visited[num//i]):
                        divisors += 2
                        visited[i] = 1
                        visited[num//i] = 1
            
            if divisors == 8:
                # print(num, divisors)
                count += 1
    
    print(count)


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
