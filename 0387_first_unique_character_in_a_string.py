class Solution:
    def firstUniqChar(self, s: str) -> int:
        # 方針
        # 1文字しか存在しない文字のidxを返す
        # 文字を辞書に全部保存するか
        # set()毎回更新すると計算量が増える
        # dictにappendしつづければよいか。集合にせずに
        # 辞書の値をリストで持つ
        # ベースケースは、ない
        # 最初に出てきたidxを保存
        # もし2個目が存在したら-1で更新

        dic_num = dict()
        for idx, cha in enumerate(s):
            if not cha in dic_num:
                dic_num[cha] = idx
            else:
                dic_num[cha] = len(s)
        if min(dic_num.values()) == len(s):
            return -1
        else:
            return min(dic_num.values())
