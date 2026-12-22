# Restaurant listing dictionary

Each retained record represents one restaurant listing. Defect counts cover all cities after exact deduplication. See outputs/part_a_results.txt and the supplemental chain count printed by code/part_a.py. Spelling counts measure distinct strings, including case and whitespace.

| Table | Column | Meaning | Unit or allowed values | Owning team | Data-quality risk |
|---|---|---|---|---|---|
| restaurants_raw.csv | restaurant_id | Listing identifier | Integer ID | Partner Systems | The 45 extra duplicate rows would inflate listing counts if IDs were assumed unique on arrival. |
| restaurants_raw.csv | restaurant_name | Display name | Text | Merchant Content | Repeated name components can merge unrelated outlets under fuzzy matching. |
| restaurants_raw.csv | city | Listing market | City name | Market Operations | Aliases, spaces and case produce 24 spellings for 12 cities and can wrongly exclude eligible listings. |
| restaurants_raw.csv | cuisine | Main cuisine | Category label | Catalog Taxonomy | Hyphens, case and spacing split 12 categories into 21 spellings. |
| restaurants_raw.csv | price_for_two | Typical cost for two | INR | Menu Operations | Extra zeros put 13 prices above INR 3000 and would swell Luxe. |
| restaurants_raw.csv | rating | Average customer score | 0 to 5 stars | Reviews | 109 blanks and 14 ratings above 5 distort quality comparisons. |
| restaurants_raw.csv | rating_count | Number of reviews behind the rating | Nonnegative count | Review Analytics | An unweighted listing mean gives sparse ratings as much influence as widely reviewed ones. |
| restaurants_raw.csv | monthly_orders | Orders received in the snapshot month | Nonnegative count | Order Operations | 13 negative counts would depress demand. |
| restaurants_raw.csv | is_chain | Membership in a restaurant chain | Yes or No, cleaned to 1 or 0 | Partner Onboarding | 89 values differ from literal Yes or No, so a case-sensitive count misses variants. |
