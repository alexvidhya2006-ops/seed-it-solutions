"""
Problem: Q1137 - N-th Tribonacci Number Problem
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2027-01-02
Language: python
"""

import json
n = int(json.loads(input())[0])
if n == 0:
  print(0)
elif n <= 2:
  print(1)
else:
  a, b, c = 0, 1, 1
  for _ in range(3, n + 1):
      a, b, c = b, c, a + b + c
  print(c)
