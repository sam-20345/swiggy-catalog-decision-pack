# Verification log

Both runs used separate signed-out ChatGPT browser conversations. The transcript blocks preserve the text returned by Copy response, including baseline interface labels. The audit below treats the synthetic outputs as the sole source of business evidence.

## Guided response

| Claim | File and check | Verdict |
|---|---|---|
| Biryani leads at 0.8050 | outputs/part_c_scores.csv, first row Biryani 0.8050 | supported |
| Biryani averages 590.35 | outputs/part_b_cuisine_table.csv, Biryani 590.3534 rounded to two decimals | supported |
| Only Biryani is stable | outputs/part_c_results.txt, stable_in_all_four = Biryani and count_stable_in_all_four = 1 | supported |
| South Indian ranks second at 0.3730 | outputs/part_c_results.txt, pick_2 = South Indian and pick_2_score = 0.3730 | supported |
| South Indian averages 442.54 | outputs/part_b_cuisine_table.csv, South Indian 442.5410 rounded to two decimals | supported |
| Mughlai ranks third at 0.2326 | outputs/part_c_results.txt, pick_3 = Mughlai and pick_3_score = 0.2326 | supported |
| Mughlai averages 332.23 | outputs/part_b_cuisine_table.csv, Mughlai 332.2267 rounded to two decimals | supported |
| Mughlai appears under headroom only among alternatives | outputs/part_c_results.txt, headroom lists Biryani, Mughlai, Bakery. Demand lists Biryani, North Indian, South Indian. Quality lists Desserts, Bakery, Biryani. | supported |
| Desserts is fourth and leads quality | outputs/part_c_scores.csv, fourth row Desserts 0.2063. outputs/part_c_results.txt, top3_quality starts with Desserts. | supported |
| South Indian merits moderate confidence and Mughlai lower confidence on stability | outputs/part_c_results.txt, South Indian survives demand alone and Mughlai headroom alone beyond the base. No calibrated confidence scale exists. | unsupported |

## Corrections before use

- The baseline ends with Korean, Mexican and Vietnamese. None appears in the 12 rows of outputs/part_c_scores.csv. Reject that shortlist for this decision.
- The baseline's Korean growth multiplier and Mexican annual volume cannot be verified from a single synthetic month. Its illustrative allocation has no basis in the scoring formula. Exclude those figures from the memo.
- Replace the guided confidence labels with the exact scenarios above. Both conditional picks disappear from two alternative rankings. A higher base score alone cannot quantify confidence.

The reviewing analyst is accountable for checking claims against the files and the category lead approves any pilot.

## Baseline versus guided

The grounding pack shifted the shortlist from outside categories to the three highest base scores. It also made every reported mean and rank traceable to a specific output. Both replies still used judgment about confidence, and neither established incremental demand.
