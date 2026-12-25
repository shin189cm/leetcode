from collections import Counter
class Solution:
    def frequencySort(self, nums: list[int]) -> list[int]:
        # 方針
        # 頻度で、昇順に並べる
        # 同じ頻度の場合は、降順に並べる
        cnt = Counter(nums)
        res = sorted(nums, key=lambda x: (cnt[x], -x))
        return res
