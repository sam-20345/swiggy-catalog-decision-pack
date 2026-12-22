# Grounding data

Synthetic monthly snapshot of Tier-1 listings.

- outputs/part_a_results.txt reports 1257 listings and 480255 orders.
- outputs/part_b_results.txt gives North Indian the highest total at 97609 and Mid the highest tier mean at 433.1409.
- outputs/part_b_cuisine_table.csv gives orders per listing of 590.3534 for Biryani, 442.5410 for South Indian and 332.2267 for Mughlai.
- outputs/part_c_scores.csv ranks Biryani 0.8050, South Indian 0.3730, Mughlai 0.2326 and Desserts 0.2063 in that order.
- outputs/part_c_results.txt gives demand picks Biryani, North Indian, South Indian. Quality picks Desserts, Bakery, Biryani. Headroom picks Biryani, Mughlai, Bakery. Only Biryani appears in all four sets.

## Decision guidelines

- Take the top three base scores. Reward orders per listing and ratings and penalize listing count.
- Call a pick stable only if present in all four sets.
- Pilot conditional picks before scaling and watch for displacement of existing orders.
- Treat score gaps as descriptive. Weight sensitivity gives no probability of success.
- Use a matched comparison area to assess incremental orders.
