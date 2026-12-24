"""
Problem: Q0.269 - Most Frequent Character in String
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-24
Language: python
"""

s=input().rstrip("\r\n")
counts={}
for ch in s:
  if ch==" ":
    continue 
  counts[ch]=counts.get(ch, 0)+1
max_char=""
max_count=0
for ch, cnt in counts.items():
  if cnt>max_count:
    max_count=cnt
    max_char=ch
print(f"{max_char}:{max_count}")
