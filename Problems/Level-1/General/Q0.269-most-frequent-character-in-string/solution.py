"""
Problem: Q0.269 - Most Frequent Character in String
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-24
Language: python
"""

s=input().replace(" ","")
m=max(s,key=s.count)
print(m+":" + str(s.count(m)))
