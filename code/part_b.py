import sys
sys.path.insert(0, ".")
import pandas as pd
from helpers import welch_test
from part_a import clean, read_raw, write_results, TIERS


def summary(df, key):
    orders = df.groupby(key)["monthly_orders"]
    return pd.DataFrame({"restaurants": orders.count(), "total_orders": orders.sum(),
                         "mean_orders": orders.mean()})


def cuisine_table(df):
    table = summary(df, "cuisine")
    table["mean_rating"] = df.groupby("cuisine")["rating"].mean()
    return table.sort_values("total_orders", ascending=False)


def add_test(results, number, df, column, first, second):
    a = df.loc[df[column] == first, "monthly_orders"]
    b = df.loc[df[column] == second, "monthly_orders"]
    values = welch_test(a, b)
    for key, value in zip(["mean_a", "mean_b", "t", "df", "p_one_tail"], values):
        results[f"test{number}_{key}"] = value
    results[f"test{number}_reject_h0"] = values[-1] < 0.05


if __name__ == "__main__":
    df, audit, _ = clean(read_raw())
    cuisines = cuisine_table(df)
    by_mean = cuisines.sort_values("mean_orders", ascending=False)
    tiers = summary(df, "price_tier").sort_values("mean_orders", ascending=False)
    df["cell"] = df.cuisine + " | " + df.price_tier
    cells = summary(df, "cell")[["restaurants", "mean_orders"]]
    cells = cells[cells.restaurants >= 10].sort_values("mean_orders", ascending=False)
    for table in (cuisines, tiers):
        assert table.total_orders.sum() == audit["total_monthly_orders"]
        assert table.restaurants.sum() == len(df)
    results = dict(top_cuisine_by_total_orders=cuisines.index[0],
                   top_cuisine_total_orders=int(cuisines.total_orders.iloc[0]),
                   top_cuisine_by_mean_orders=by_mean.index[0],
                   top_cuisine_mean_orders=by_mean.mean_orders.iloc[0],
                   top_price_tier_by_mean_orders=tiers.index[0])
    for name in TIERS:
        results["mean_orders_" + name] = tiers.loc[name, "mean_orders"]
    results.update(cells_with_10_or_more=len(cells), best_cell=cells.index[0],
                   best_cell_mean_orders=cells.mean_orders.iloc[0])
    add_test(results, 1, df, "price_tier", "Premium", "Mid")
    add_test(results, 2, df, "cuisine", "Pizza", "Mughlai")
    write_results("b", results)
    for name, table in [("cuisine", cuisines), ("tier", tiers), ("cell", cells)]:
        table.to_csv(f"outputs/part_b_{name}_table.csv", index_label=table.index.name, float_format="%.4f")
