# Where orders concentrate

North Indian generates the most monthly orders (97609), while Biryani leads per restaurant (590.3534). North Indian has 192 listings against Biryani’s 116, enough to outweigh its lower mean of 508.3802.

Mid leads both total orders (252088) and orders per restaurant (433.1409). Among the 26 cuisine and price combinations with at least 10 restaurants, Biryani | Mid leads with 627.2469 orders per restaurant across 81 listings.

## Two one-sided Welch tests

Both tests use α = 0.05 and compare mean monthly orders per restaurant.

**Premium versus Mid.** H0 is μPremium ≥ μMid. H1 is μPremium < μMid. Premium averages 325.3695 against Mid’s 433.1409. The one-tailed p-value rounds to 0.0000 and is below α, so reject H0. A Type I error would mean concluding Premium trails Mid when its true mean is at least as high, potentially diverting onboarding effort from productive partners.

**Pizza versus Mughlai.** H0 is μPizza ≥ μMughlai. H1 is μPizza < μMughlai. The sample means are 332.1134 and 332.2267 respectively. With one-tailed p = 0.4979, fail to reject H0. Sampling uncertainty can hide a real deficit. This test establishes neither that Pizza performs at least as well as Mughlai nor that their means are equal. A Type II error would mean missing a real Pizza shortfall and allocating comparable resources despite lower demand.

City mix could explain part of the tier pattern if Mid listings cluster in larger markets with more orders, so the association cannot establish a causal effect of price.

Sources are outputs/part_b_results.txt, outputs/part_b_cuisine_table.csv, outputs/part_b_tier_table.csv and outputs/part_b_cell_table.csv.
