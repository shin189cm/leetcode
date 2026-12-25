"""
Problem: 1636_sort_array_by_increasing_frequency.py
    - 整数の配列を、出現回数の少ない順に並べ替える。出現回数が同じ数は、大きい順に並べる。
URL: https://leetcode.com/problems/sort-array-by-increasing-frequency/
Difficulty: Easy
Category: Array, Hash Table, Sorting

Complexity:
- Time: O(N log N)
    - 頻度を数えるのに O(N)、並べ替えに O(N log N)。
- Space: O(N)
    - 頻度の辞書と、sorted が作る新しいリスト。

Approach:
1. Counter で、数ごとの頻度を数える。
2. sorted の key に (頻度, -数) のタプルを渡す。
   1つ目の値（頻度）の昇順で比べ、同じなら2つ目の値（-数）で比べる。

memo:
- 2026-12-24 初見（腕試し）：約7分で時間切れ（方針のコメントまで）。答え合わせのあとにAC。
- key の lambda の x には、nums から取り出した数が1つずつ入る。
  cnt[nums] や x.values() ではなく、cnt[x] と書く。
- nums をそのまま並べ替えれば、同じ数は出現回数だけ残る。value 回くり返して append する手順は要らない。
- 普通の dict で、キーがないまま cnt[val] += 1 と書くと KeyError になる。
  Counter、defaultdict(int)、cnt.get(val, 0) + 1 のどれかを使うと、場合分けが要らない。
- sorted(nums) は新しいリストを返す。nums.sort() は None を返すので、return nums.sort() とは書かない。
- 2026-12-25 再トライ：2分15秒でAC（ノーヒント）。
- sorted は、全部の要素の (頻度, -数) を先に作り、その昇順に元の数を並べる。
  返るリストに入るのは、タプルではなく元の数。
"""

from collections import Counter


class Solution:
    def frequencySort(self, nums: list[int]) -> list[int]:
        cnt = Counter(nums)
        return sorted(nums, key=lambda x: (cnt[x], -x))
