"""
Problem: 1207_unique_number_of_occurrences.py
    - 整数の配列で、数ごとの出現回数が、互いに重複していなければ True を返す。
URL: https://leetcode.com/problems/unique-number-of-occurrences/
Difficulty: Easy
Category: Array, Hash Table

Complexity:
- Time: O(N)
    - N は配列の長さ。頻度を数えるのも、頻度を set に入れるのも、1回ずつの走査で済む。
- Space: O(N)
    - 頻度の辞書と、頻度の set。

Approach:
1. Counter で、数ごとの頻度を数える。
2. 頻度を set に入れて、重複を除く。
3. 数の種類（len(cnt)）と、頻度の種類（len(set(cnt.values()))）が同じなら、頻度に重複がない。

memo:
- 2026-12-25 初見：3分50秒でAC（ノーヒント）。
- Counter のキーは、もともと重複しない。数の種類は、len(set(arr)) を作らなくても len(cnt) でわかる。
"""

from collections import Counter


class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        cnt = Counter(arr)
        return len(cnt) == len(set(cnt.values()))
