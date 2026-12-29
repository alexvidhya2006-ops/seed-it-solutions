"""
Problem: Q0.174 - Find Maximum Digit in a Number
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-29
Language: python
"""

s=input().strip()
max_digit='0'
for ch in s:
  if '0' <= ch <= '9' and ch > max_digit:
    max_digit=ch
    if max_digit=='9':
      break
print(max_digit)
