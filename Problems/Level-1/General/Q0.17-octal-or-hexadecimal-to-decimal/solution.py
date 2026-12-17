"""
Problem: Q0.17 - Octal or Hexadecimal to Decimal
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-17
Language: python
"""

import sys, json, math, collections, itertools, heapq, bisect, functools
from functools import reduce
from typing import *

import sys

def main():
    s = input().strip()
    if s. lower(). startswith("0x"):
      print(int(s, 16))
    elif s. startswith("0") and len(s) > 1:
      print(int(s, 8))
    else:
      print(int(s))
      
      
    pass

if __name__ == '__main__':
    main()
