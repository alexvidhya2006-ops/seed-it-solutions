"""
Problem: Q0.28 - Maximum of Three Numbers using Ternary
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-18
Language: python
"""

import sys, json, math, collections, itertools, heapq, bisect, functools
from functools import reduce
from typing import *

import sys

def main():
    a, b, c = map(int, input().split())
    max_val = (a if a > c else c) if a > b else (b if b > c else c)
    print(max_val)
    pass

if __name__ == '__main__':
    main()
