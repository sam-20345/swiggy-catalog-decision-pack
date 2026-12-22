import sys
sys.path.insert(0, ".")
import pandas as pd
from part_a import clean, read_raw, write_results
from part_b import cuisine_table


def rank(z, demand, quality, supply):
    table = z.copy()
    table["score"] = demand*z.z_mean_orders + quality*z.z_mean_rating + supply*z.z_restaurants
    return table.sort_values("score", ascending=False)


if __name__ == "__main__":
    df, _, _ = clean(read_raw())
    cuisines = cuisine_table(df)
    assert len(cuisines) == 12
    z = pd.DataFrame(index=cuisines.index)
    for name in ["mean_orders", "mean_rating", "restaurants"]:
        column = cuisines[name]
        z["z_" + name] = (column - column.mean()) / column.std()
    base = rank(z, 0.50, 0.30, -0.20)
    picks = list(base.head(3).index)
    results = {f"pick_{i}": name for i, name in enumerate(picks, 1)}
    for i, name in enumerate(picks, 1):
        results[f"pick_{i}_score"] = base.loc[name, "score"]
    stable = picks.copy()
    for label, weights in [("demand", (0.70, 0.20, -0.10)), ("quality", (0.30, 0.50, -0.20)),
                           ("headroom", (0.40, 0.20, -0.40))]:
        leaders = rank(z, *weights).head(3).index
        results["top3_" + label] = "; ".join(leaders)
        stable = [name for name in stable if name in leaders]
    results["stable_in_all_four"] = "; ".join(stable) or "none"
    results["count_stable_in_all_four"] = len(stable)
    write_results("c", results)
    base.to_csv("outputs/part_c_scores.csv", index_label="cuisine", float_format="%.4f")
