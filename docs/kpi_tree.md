# Monthly orders across Tier-1 listings

**North Star · 480255 monthly orders** (total_monthly_orders, owned by Category Strategy). Sum monthly_orders across the cleaned Tier-1 listings.

The two direct factors are listing count and mean orders per listing. Using outputs/part_a_results.txt, tier1_rows × mean_monthly_orders = 1257 × 382.0644 = 480254.9508 ≈ 480255. The small difference comes entirely from displaying the mean to four decimals.

| Branch | Metric and current value | Owner | How it moves orders |
|---|---|---|---|
| Supply | tier1_rows = count of scoped listings = 1257 | Restaurant Acquisition | More listings increase total orders if average demand holds. |
| Demand | mean_monthly_orders = mean(monthly_orders) = 382.0644 | Consumer Growth | At fixed supply each gain in average orders applies across the catalog. |
| Demand → Mid | mean_orders_Mid = mean(monthly_orders where price_tier is Mid) = 433.1409 | Mid-tier Category Management | Higher productivity across the 582 Mid listings lifts the overall mean if other tiers hold steady. |

The Mid mean comes from outputs/part_b_results.txt and the count from tier_Mid in outputs/part_a_results.txt. This subgroup feeds the demand branch and must not be counted again.

## Guardrails

All inputs below are in outputs/part_a_results.txt.

| Metric and calculation | Owner | Risk to watch |
|---|---|---|
| Tier-1 mean_rating_clean = mean(rating) = 4.0872 | Partner Quality | Accelerated onboarding could admit weaker partners and lower satisfaction. |
| Tier-1 chain share = chain_restaurants / tier1_rows = 245 / 1257 ≈ 19.49% | Partner Diversity | Signing chains in bulk could raise concentration and crowd out independents. |
| All-city blank-rating share before repair = blank_rating / rows_after_dedupe = 109 / 1620 ≈ 6.73% | Catalog Data Quality | Adding unrated listings quickly could increase reliance on imputation and obscure quality changes. |

This tree is descriptive. Part C adds a prescriptive ranking of where to test additional supply.
