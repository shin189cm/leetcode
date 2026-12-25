from collections import Counter
class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        # 方針
        # 頻度に重複がなければtrue
        # 要素のユニーク数と、頻度のユニーク数を比較する
        cnt = Counter(arr)
        n_uni = len(set(arr))        
        f_uni = len(set(cnt.values()))
        return n_uni == f_uni
