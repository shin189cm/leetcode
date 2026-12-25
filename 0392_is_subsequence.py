class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        # 方針
        # 手動で考えると、sの1文字目を見つけたら、sの2文字目をtで見つけた1文字目以降で探す。
        # 出現場所を全部保存しておいて、大小関係が成立するか？など難しく考えないほうがよさそう
        # tを1文字ずつ走査する。sの1文字目を見つけたら、sの2文字めの探索を開始する。
        # ベースケース処理もset()使えば不可能ではないが、そこまではいったんやらない。
        # sとtが0文字の場合もある。
        len_s = len(s)
        if len_s == 0:
            return True
        idx = 0
        for cha in t:
            if cha == s[idx]:
                idx += 1
            if idx == len_s:
                return True
        return False
