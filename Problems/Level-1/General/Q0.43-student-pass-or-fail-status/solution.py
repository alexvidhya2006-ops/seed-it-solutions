"""
Problem: Q0.43 - Student Pass or Fail Status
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
    mark = int(input().strip())
    if mark >= 35:
      print("Pass")
    else:
      print("Fail")
    pass

if __name__ == '__main__':
    main()
