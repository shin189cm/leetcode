"""
Problem: 1484_group_sold_products_by_the_date.py
    - 販売記録から、日付ごとに、売れた商品の種類の数と、商品名をアルファベット順にカンマでつないだ文字列を作る。
URL: https://leetcode.com/problems/group-sold-products-by-the-date/
Difficulty: Easy
Category: pandas, groupby

Complexity:
- Time: O(N log N)
    - N は行数。商品名の長さは定数とみなす。日付のグループ分けと、商品名の並べ替えにかかる。
- Space: O(N)
    - 結果の表と、つないだ文字列。

Approach:
1. groupby("sell_date") で日付ごとに分け、["product"] で集計する列を選ぶ。
2. agg に「新しい列名=集計方法」の形で渡す。
    - num_sold: "nunique" で、種類の数を数える（"count" は行数なので、同じ商品が2行あると 2 になる）。
    - products: 重複を除く（unique）、並べ替える（sorted）、つなぐ（join）の順に処理する。
3. reset_index() で、インデックスになった sell_date を列に戻す。

memo:
- 2026-12-24 初見（腕試し）：約7分で時間切れ。答え合わせのあとにAC。
- pd.groupby は存在しない。DataFrame の後ろに .groupby(...) と付ける。
- join は、つなぐ記号が前、つなぐ対象がカッコの中。list(...).join(",") はエラーになる。
- for 文で日付ごとに絞り込む必要はない。agg に lambda を渡すと、s に1グループ分の値がまとめて入る。
- 全体を ( ) で囲むと、ピリオドの前で改行できる。
- 2026-12-25 再トライ：4分15秒でAC（ノーヒント）。
- 集計する元の列が2つ以上あるときは、["product"] で1列に絞らない。
  agg の中で「新しい列名=("元の列名", "集計方法")」と書く。
- "size" は行数、"nunique" は種類の数を数える。
"""

import pandas as pd


def categorize_products(activities: pd.DataFrame) -> pd.DataFrame:
    res = (
        activities
        .groupby("sell_date")["product"]
        .agg(
            num_sold="nunique",
            products=lambda s: ",".join(sorted(s.unique())),
        )
        .reset_index()
    )
    return res
