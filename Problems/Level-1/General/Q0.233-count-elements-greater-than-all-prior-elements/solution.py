"""
Problem: Q0.233 - Count Elements Greater Than All Prior Elements
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-29
Language: python
"""

import sys
data=sys.stdin.read().split()
if data:
  n=int(data[0])
  nums=map(int,data[1:n+1])
  first=next(nums,None)
  if first is None:
    print(0)
  else:
    max_so_far=first
    count=1
    for x in nums:
      if x>max_so_far:
        count+=1
        max_so_far=x
    print(count)
