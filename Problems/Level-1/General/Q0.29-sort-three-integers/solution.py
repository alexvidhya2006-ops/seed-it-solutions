"""
Problem: Q0.29 - Sort Three Integers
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
    nums = list(map(int, input().split()))
    nums.sort()
    print(*nums)
    pass

if __name__ == '__main__':
    main()
