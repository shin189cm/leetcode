"""
Problem: 0392_is_subsequence.py
    - 文字列 t から文字をいくつか消すと s になるか（残した文字の順番は変えない）を返す。
URL: https://leetcode.com/problems/is-subsequence/
Difficulty: Easy
Category: Two Pointers, String

Complexity:
- Time: O(T)
    - T は t の長さ。t を先頭から1回だけ走査する。
- Space: O(1)
    - 持つのは、s の何文字目を探しているかを表す変数 idx だけ。

Approach:
1. idx を「s のうち、見つかった文字の数」とする。次に探すのは s[idx]。
2. t を先頭から1文字ずつ見て、s[idx] と一致したら idx を1つ進める。
3. 最後に idx が len(s) と同じなら、s の全部の文字が順番どおりに見つかっている。

memo:
- 2026-12-25 初見：9分30秒でAC（ノーヒント）。
- s が空文字列の場合を見落とした。下の形なら、最初から idx == len(s) == 0 なので、特別扱いが要らない。
- 終わりの条件を idx == len(s) - 1 と書いて、直した。idx は「見つかった文字の数」なので、
  全部見つかったときは len(s) になる。
"""


class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        idx = 0
        for cha in t:
            if idx < len(s) and cha == s[idx]:
                idx += 1
        return idx == len(s)
