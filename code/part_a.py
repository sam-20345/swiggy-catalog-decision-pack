import sys
sys.path.insert(0, ".")
from pathlib import Path
from helpers import load_csv, count_distinct, drop_exact_duplicates, fmt

OUT = Path("outputs")
CITIES = ["Mumbai", "Delhi", "Bengaluru", "Hyderabad", "Chennai", "Kolkata", "Pune", "Ahmedabad"]
TIERS = ["Budget", "Mid", "Premium", "Luxe"]


def write_results(part, results):
    OUT.mkdir(exist_ok=True)
    with (OUT / f"part_{part}_results.txt").open("w", encoding="utf8", newline="") as file:
        for key, value in results.items():
            print(key, "=", fmt(value), file=file)


def city_name(value):
    names = {"bangalore": "Bengaluru", "new delhi": "Delhi", "bombay": "Mumbai",
             "calcutta": "Kolkata", "madras": "Chennai"}
    key = value.strip().lower()
    return names.get(key, key.title())


def cuisine_name(value):
    key = value.strip().lower().replace("-", " ")
    return ("fast food" if key == "fastfood" else key).title()


def chain_flag(value):
    return int(value.strip().lower() in ("yes", "y"))


def tier(price):
    if price < 300:
        return "Budget"
    if price < 600:
        return "Mid"
    if price < 1000:
        return "Premium"
    return "Luxe"


def read_raw():
    return load_csv("data/restaurants_raw.csv")


def clean(raw):
    df = drop_exact_duplicates(raw).copy()
    chain_variants = int((~df.is_chain.isin(["Yes", "No"])).sum())
    bad_rating = df.rating > 5
    bad_price = df.price_for_two > 3000
    bad_orders = df.monthly_orders < 0
    results = dict(raw_rows=len(raw), duplicate_rows=len(raw)-len(df), rows_after_dedupe=len(df),
                   blank_rating=int(df.rating.isna().sum()), impossible_rating=int(bad_rating.sum()),
                   impossible_price=int(bad_price.sum()), negative_orders=int(bad_orders.sum()),
                   distinct_city_spellings_before=count_distinct(df.city),
                   distinct_cuisine_spellings_before=count_distinct(df.cuisine))
    df["city"] = df.city.map(city_name)
    df["cuisine"] = df.cuisine.map(cuisine_name)
    df["is_chain"] = df.is_chain.map(chain_flag)
    results.update(distinct_city_after=count_distinct(df.city),
                   distinct_cuisine_after=count_distinct(df.cuisine))
    assert results["distinct_city_after"] == results["distinct_cuisine_after"] == 12

    # Freeze the three all-city medians before modifying observations.
    results.update(median_valid_rating=float(df.loc[df.rating <= 5, "rating"].median()),
                   median_valid_price=float(df.loc[df.price_for_two <= 3000, "price_for_two"].median()),
                   median_valid_orders=float(df.loc[df.monthly_orders >= 0, "monthly_orders"].median()))
    df.loc[bad_rating, "rating"] = results["median_valid_rating"]
    df.loc[bad_price, "price_for_two"] = results["median_valid_price"]
    df.loc[bad_orders, "monthly_orders"] = results["median_valid_orders"]
    results["mean_rating_observed"] = df.rating.mean()
    df["rating"] = df.rating.fillna(results["mean_rating_observed"])
    scope = df[df.city.isin(CITIES)].copy()
    scope["price_tier"] = scope.price_for_two.map(tier)
    results.update(tier1_rows=len(scope), tier2_rows_excluded=len(df)-len(scope),
                   chain_restaurants=int(scope.is_chain.sum()))
    for name in TIERS:
        results["tier_" + name] = int((scope.price_tier == name).sum())
    results.update(total_monthly_orders=int(scope.monthly_orders.sum()),
                   mean_monthly_orders=scope.monthly_orders.mean(), mean_rating_clean=scope.rating.mean())
    assert scope.restaurant_id.is_unique and not scope.isna().any().any()
    return scope, results, chain_variants


if __name__ == "__main__":
    raw = read_raw()
    fingerprint = (f"restaurants_raw.csv rows = {len(raw)}\n"
                   f"sum of monthly_orders = {raw.monthly_orders.sum()}\n"
                   f"sum of price_for_two = {raw.price_for_two.sum()}\n")
    print(fingerprint, end="")
    assert (len(raw), raw.monthly_orders.sum(), raw.price_for_two.sum()) == (1665, 538485, 800700)
    frame, results, variants = clean(raw)
    write_results("a", results)
    with (OUT / "fingerprint.txt").open("w", encoding="utf8", newline="") as file:
        file.write(fingerprint)
    print("Noncanonical is_chain after deduplication =", variants)
