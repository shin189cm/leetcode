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
    - 持つのは、s のうち見つかった文字の数 n_found だけ。

Approach:
1. n_found を「s のうち、見つかった文字の数」とする。次に探すのは s[n_found]。
2. t を先頭から1文字ずつ見て、s[n_found] と一致したら n_found を1つ進める。
3. 最後に n_found が len(s) と同じなら、s の全部の文字が順番どおりに見つかっている。

memo:
- 2026-12-25 初見：9分30秒でAC（ノーヒント）。
- s が空文字列の場合を見落とした。下の形なら、最初から n_found == len(s) == 0 なので、特別扱いが要らない。
- 終わりの条件を idx == len(s) - 1 と書いて、直した。
  変数名を n_found（見つかった文字の数）にすると、全部見つかったときは len(s) だとわかる。
- n_found < len(s) を先に書く。ないと、全部見つかったあとに s[n_found] を読んで IndexError になる。
"""


class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        n_found = 0
        for cha in t:
            if n_found < len(s) and cha == s[n_found]:
                n_found += 1
        return n_found == len(s)
