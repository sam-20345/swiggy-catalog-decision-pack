# Swiggy restaurant catalog decision pack

**Start with Biryani. Test South Indian and Mughlai on a smaller scale.** North Indian leads monthly volume, but Biryani leads orders per listing and remains in the top three under every weighting.

This is a synthetic BITSoM case. It describes one month across eight Tier-1 cities. No result describes real Swiggy operations.

## Read the decision

Start with docs/executive_memo.md. For the decision criteria and trade-offs, see docs/part_c_findings.md. The tests and the chart tables are in docs/part_b_findings.md and docs/chart_spec.md. The definitions and controls are in docs/data_dictionary.md and docs/kpi_tree.md.

The agent folder contains the specification, grounding pack, two signed-out ChatGPT browser transcripts and a verification log. Treat the baseline as unverified model output. Only the files under outputs/ supply evidence for the decision.

## Reproduce from the repository root

Tested with Python 3.12.16. Use a fresh Python 3.12 environment and the three package versions in requirements.txt. On Windows substitute python for python3 throughout if necessary.

```sh
python3 -m pip install -r requirements.txt
python3 generate_data.py
python3 code/part_a.py
python3 code/part_b.py
python3 code/part_c.py
```

The generator recreates the ignored data/ directory. Part A validates the raw fingerprint and prints the extra chain audit to the console to keep the prescribed results schema intact. B and C call the same cleaning function. C rebuilds the cuisine table in memory to preserve precision. All eight output files are regenerated. With Git, check for changes using `git diff --exit-code -- outputs`.

### Raw fingerprint

```text
restaurants_raw.csv rows = 1665
sum of monthly_orders = 538485
sum of price_for_two = 800700
```

### Cleaning decisions in execution order

1. Keep the first exact copy in file order so duplicated listings cannot inflate demand.
2. Count defects after deduplication and before repair so repeated copies and later corrections cannot distort the audit.
3. Map city aliases, spelling variants and chain flags to consistent labels so the same business category cannot be split across groups.
4. Freeze valid all-city medians for rating (4.1000), price (INR 370.0000) and orders (278.0000) before replacing any impossible value so extreme errors cannot pull the replacements upward or downward.
5. Compute the all-city nonblank rating mean after those repairs (4.0911 displayed) and fill blanks with its full value to retain real order records while preserving that mean.
6. Restrict the decision to the eight specified cities after imputation so the catalog plan covers only its target markets.
7. Assign Budget below INR 300, Mid from INR 300 to below INR 600, Premium from INR 600 to below INR 1000 and Luxe from INR 1000 upward so every corrected price maps to one comparable band.

### AI assistance

OpenAI Codex drafted and executed the cleaning, aggregations, tests, scoring and sensitivity code, prepared the written analysis and checked reproducibility. The supplied generator and helpers are unchanged. Signed-out ChatGPT produced the two Part D replies. A human reviewer remains responsible for checking the reasoning and approving any decision.
