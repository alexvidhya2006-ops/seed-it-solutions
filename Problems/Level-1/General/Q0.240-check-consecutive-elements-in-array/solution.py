"""
Problem: Q0.240 - Check Consecutive Elements in Array
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2027-01-02
Language: python
"""

import sys
d = sys. stdin. read(). split()
n = int(d[0])
a = list(map(int, d[1 : 1 + n]))
print("Yes" if len(a) == n and max(a) - min(a) == n - 1 and len(set(a)) == n else "No")
