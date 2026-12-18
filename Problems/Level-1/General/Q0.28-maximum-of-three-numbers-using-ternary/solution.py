"""
Problem: Q0.28 - Maximum of Three Numbers using Ternary
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-18
Language: python
"""

a,b,c=map(int,input().split())
maximum=a if(a>b and a>c) else(b if b>c else c)
print(maximum)
