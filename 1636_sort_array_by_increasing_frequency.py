class Solution:
    def frequencySort(self, nums: list[int]) -> list[int]:
        # 方針
        # 頻度の昇順
        # どう頻度の場合は、降順
        # まず頻度のmapを作る
        # 次に頻度が大きいものを取り出す
        # 値の降順にする
        # そのdictのkeyを並べる
        # keyの値を、value回数繰り返してappenedする
        # 1. 頻度の辞書 cnt を作る
        cnt = dict()
        for val in nums:
            if val not in cnt:
                cnt[val] = 1
            else:
                cnt[val] += 1 # 要素がないとエラーになった
        # 2. 並べ替えた結果を返す
        res = sorted(nums, key=lambda x: (cnt[x], -x))
        return res
