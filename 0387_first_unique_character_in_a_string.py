class Solution:
    def firstUniqChar(self, s: str) -> int:
        # 方針
        # かぶりがない文字列のうち、登場が最速のものを返す
        # かぶりがない文字列がない場合は、-1を返す
        # 全部の文字列のidxを辞書に保存する
        # もしすでにidxが保存されていれば、len(s)にする（ありえないidx）
        # defaultdictだと0が入っちゃう
        # ベースケースは無し
        dic_idx = dict()
        for idx, cha in enumerate(s):
            if cha not in dic_idx:
                dic_idx[cha] = idx
            else:
                dic_idx[cha] = len(s)
        if min(dic_idx.values()) == len(s):
            return -1
        else:
            return min(dic_idx.values())
