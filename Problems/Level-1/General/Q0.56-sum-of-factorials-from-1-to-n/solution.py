"""
Problem: Q0.56 - Sum of Factorials from 1 to N
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-19
Language: python
"""

n=int(input())
a=0
f=1
for i in range(1, n+1):
  f*=i
  a+=f
print(a)
