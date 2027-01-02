"""
Problem: Q268 - Missing Number
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2027-01-02
Language: python
"""

import ast
a=ast.literal_eval(input())
if isinstance(a[0],list):
    a = a[0]
n =len (a)
print(n * (n + 1) // 2 - sum(a))
