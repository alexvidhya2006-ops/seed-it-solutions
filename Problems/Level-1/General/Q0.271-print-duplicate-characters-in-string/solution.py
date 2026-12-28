"""
Problem: Q0.271 - Print Duplicate Characters in String
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-28
Language: python
"""

s=input().lower()
counts={}
for ch in s:
  if ch != ' ':
    counts[ch]=counts.get(ch, 0)+1
duplicates=[ch for ch, freq in counts.items() if freq > 1]
print(' '.join(duplicates))
