import pandas as pd

def categorize_products(activities: pd.DataFrame) -> pd.DataFrame:
    # for文で、日付でフィルタして、そのproductの文字列を結合する
    # productsという列にappendする
    # というのは最適ではなかった。
    res = activities.groupby("sell_date")["product"].agg(num_sold = "nunique", products = lambda s: ",".join(sorted(s.unique()))).reset_index()
    return res
