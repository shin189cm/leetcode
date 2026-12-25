"""
Problem: 0387_first_unique_character_in_a_string.py
    - 文字列の中で1回しか出ない文字のうち、最初に出てくるものの位置を返す。なければ -1 を返す。
URL: https://leetcode.com/problems/first-unique-character-in-a-string/
Difficulty: Easy
Category: Hash Table, String, Counting

Complexity:
- Time: O(N)
    - N は文字列の長さ。文字列を2回走査する。辞書の検索と更新は平均 O(1)。
- Space: O(1)
    - 入力が英小文字だけなので、辞書のキーは最大26個。

Approach:
1. Counter で、文字ごとの出現回数を数える。
2. 文字列を先頭から見て、出現回数が1の文字が見つかったら、その位置を返す。
3. 最後まで見つからなければ -1 を返す。

memo:
- 2026-12-24 初見（腕試し）：16分で時間切れ。答え合わせのあと、1か所の修正でAC。
- WA の原因：min(dic_num) と書いた。辞書をそのまま min に渡すと、値ではなくキーを比べる。
  "leetcode" では、位置の 0 ではなく文字の 'c' が返った。
- 直し方：min(dic_num.values()) と書く。values は辞書のメソッドなので、辞書の名前の後ろに付ける。
- 自分の方針（位置を辞書に入れ、2回目以降は len(s) で上書きする）でも O(N) で解ける。
  下の firstUniqChar_index を参照。
- 2026-12-25 再トライ：7分30秒でAC（ノーヒント）。位置を辞書に入れる方針で、min(dic_idx.values()) を正しく書けた。
- 同じ min(...) を2回書かずに、先に変数へ入れる。
- Counter の方法は、len(s) のような目印の値も min も要らないので、書き間違いが起きにくい。
- Counter のキーは、初めて出てきた順に入る。ただし print(cnt) の表示は、回数の多い順になる。
"""

from collections import Counter


class Solution:
    def firstUniqChar(self, s: str) -> int:
        cnt = Counter(s)
        for idx, cha in enumerate(s):
            if cnt[cha] == 1:
                return idx
        return -1

    def firstUniqChar_index(self, s: str) -> int:
        """別解：文字ごとに位置を持つ。2回以上出た文字は、位置を len(s) で上書きする。"""
        first_idx = {}
        for idx, cha in enumerate(s):
            if cha not in first_idx:
                first_idx[cha] = idx
            else:
                first_idx[cha] = len(s)
        res = min(first_idx.values())
        return -1 if res == len(s) else res
