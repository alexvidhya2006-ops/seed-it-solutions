"""
Problem: Q0.278 - Reverse Odd Length Words in Sentence
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-28
Language: python
"""

sentence=input()
words=sentence.split()
result=[word[::-1] if len(word) % 2==1 else word for word in words]
print(" ".join(result))
