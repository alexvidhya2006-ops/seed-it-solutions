"""
Problem: Q0.323 - Top K Frequent Elements
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-30
Language: python
"""

n=int(input())
a=list(map(int,input().split()))
k=int(input())
d={}
for i in a:
  d[i]=d.get(i, 0)+1
s=sorted(d, key=lambda x: -d[x])
print(*s[:k])
