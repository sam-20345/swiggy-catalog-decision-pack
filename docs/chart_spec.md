# Catalog decision dashboard

Use a colour-blind-friendly blue and orange palette with direct text labels. Hue identifies categories and saturation indicates ordered magnitude where specified. Keep scales linear and fixed during filtering. A lie factor above 1 exaggerates differences, so preserve proportional bar lengths and avoid area effects.

## Which cuisine captures the most orders?

Use horizontal bars for a comparison of category totals. The y-axis lists cuisines in descending volume and the x-axis measures monthly orders from zero. Zero makes length proportional to volume. Use blue for all bars and an orange outline plus a text label for the selection.

From outputs/part_b_cuisine_table.csv

| cuisine | total_orders |
|---|---:|
| North Indian | 97609 |
| Fast Food | 72194 |
| Biryani | 68481 |
| South Indian | 53990 |
| Chinese | 53622 |
| Pizza | 32215 |
| Mughlai | 24917 |
| Desserts | 21060 |
| Street Food | 20337 |
| Bakery | 16951 |
| Continental | 10464 |
| Healthy Bowls | 8415 |

## Does a large catalog coincide with high demand per restaurant?

Use a scatterplot for the relationship between supply and productivity. The x-axis counts restaurants and the y-axis measures monthly orders per restaurant. Start both at zero to retain the context of absolute size and avoid visually magnifying small gaps. Label each dot by cuisine. Use equal-sized blue circles with increasing saturation for higher mean ratings in stars, and print the rating beside each dot.

From outputs/part_b_cuisine_table.csv

| cuisine | restaurants | mean_orders | mean_rating |
|---|---:|---:|---:|
| North Indian | 192 | 508.3802 | 4.0635 |
| Fast Food | 155 | 465.7677 | 3.8124 |
| Biryani | 116 | 590.3534 | 4.1004 |
| South Indian | 122 | 442.5410 | 4.1838 |
| Chinese | 141 | 380.2979 | 3.8902 |
| Pizza | 97 | 332.1134 | 4.0125 |
| Mughlai | 75 | 332.2267 | 4.2032 |
| Desserts | 96 | 219.3750 | 4.5202 |
| Street Food | 72 | 282.4583 | 3.9636 |
| Bakery | 70 | 242.1571 | 4.3551 |
| Continental | 65 | 160.9846 | 4.0751 |
| Healthy Bowls | 56 | 150.2679 | 4.2581 |

## Which cuisines clear the investment cutoff?

Use diverging horizontal bars to compare signed scores. The y-axis lists cuisines in descending score order. The x-axis shows unitless score points with a visible zero line and symmetric limits. Start bars at zero to preserve direction and magnitude. Use blue for the top three and orange for the rest, with a divider after third place. Zero denotes the standardized average profile. The decision cutoff is rank-based.

From outputs/part_c_scores.csv

| cuisine | score |
|---|---:|
| Biryani | 0.8050 |
| South Indian | 0.3730 |
| Mughlai | 0.2326 |
| Desserts | 0.2063 |
| Bakery | 0.1634 |
| North Indian | 0.0914 |
| Pizza | -0.1612 |
| Healthy Bowls | -0.2448 |
| Fast Food | -0.2628 |
| Street Food | -0.2928 |
| Chinese | -0.3842 |
| Continental | -0.5259 |

## Layout and interaction

Tile the volume bars on the left and the scatterplot on the right, with the ranking across the bottom. Selecting a bar in the volume chart filters the other views by cuisine. Give the reader a cuisine multi-select and a reset to all cuisines. Keep scores, pick labels and ranks fixed to the full catalog so selecting a subset cannot change the decision.
