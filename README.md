# Swiggy Restaurant Catalog Decision Pack

*BITSoM · Business Analytics with Gen & Agentic AI · Synthetic case study*

**Where should Swiggy add restaurants next?** North Indian leads with 97,609 monthly orders across 192 listings. Biryani has just 116 listings, yet each averages 590.3534 orders against 508.3802 for North Indian. That difference changes which cuisine looks most promising for expansion.

> **Recommendation**  
> Start with a Mid-tier Biryani pilot. Test South Indian and Mughlai on a smaller scale. Compare total orders in pilot areas with matched areas to see whether new restaurants attract additional orders or take them from existing partners.

| Tier-1 cities | Restaurant listings | Cuisines | Monthly orders |
|:---:|:---:|:---:|:---:|
| **8** | **1,257** | **12** | **480,255** |

The data covers one simulated month. These findings describe the case only and cannot establish how real Swiggy customers would respond.

## Why these three cuisines?

The investment score rewards orders per listing and customer ratings while giving less weight to cuisines with many existing restaurants. Each metric is standardized across the 12 cuisines so the units are comparable.

`Score = 0.50 × z(orders per listing) + 0.30 × z(mean rating) − 0.20 × z(listing count)`

| Rank | Cuisine | Orders per listing | Mean rating | Score | When it stays in the top three |
|---:|---|---:|---:|---:|---|
| 1 | **Biryani** | 590.3534 | 4.1004 | **0.8050** | All four weight sets |
| 2 | **South Indian** | 442.5410 | 4.1838 | **0.3730** | Base and demand |
| 3 | **Mughlai** | 332.2267 | 4.2032 | **0.2326** | Base and headroom |

**How much do priorities matter?** Biryani stays in the top three even when quality takes priority. Under that weighting, Desserts moves into first place. The rankings show how the decision changes with management priorities. They cannot predict a pilot’s probability of success.

## What the order data shows

- **Price tier.** Mid restaurants averaged 433.1409 monthly orders per listing versus 325.3695 for Premium. A one-sided Welch test supports the difference at the 5% significance level. City mix could explain part of the gap.
- **Cuisine and price together.** Mid-tier Biryani led the 26 groups with at least 10 listings, averaging 627.2469 orders across 81 restaurants.
- **A close comparison.** The Pizza versus Mughlai test found insufficient evidence that Pizza receives fewer orders (`p = 0.4979`). Equality remains unproven.

## Tools and libraries used

| Tool / library | Version | Role in the project |
|---|---|---|
| Python | 3.12.16 | Runs the data generator and the end-to-end analytical pipeline. |
| pandas | 2.2.3 | Data cleaning, missing-value handling, grouping, aggregations and cuisine rankings. |
| NumPy | 2.3.5 | Numerical calculations, sample variances and Welch test statistics. |
| SciPy | 1.17.0 | Student's t-distribution probabilities for one-sided hypothesis tests. |
| Python standard library | Built-in | `csv`, `random`, `os` and `pathlib` support reproducible data generation and file handling. |
| ChatGPT | Free, signed-out chat | Baseline and grounded Catalog Adviser experiments in Part D. |
| OpenAI Codex | AI-assisted development | Code drafting, analytical execution, documentation and reproducibility checks. |
| Git & GitHub | Version control | Tracks source code, documentation and reproducible analysis outputs. |
| Markdown | Documentation | Presents the decision pack, chart specifications, agent instructions and executive memo. |

The Python dependencies are pinned in [requirements.txt](requirements.txt). The adviser is prompt-based and requires no paid API, external database or deployment.

## Explore the project

| To understand… | Start here | Supporting files |
|---|---|---|
| The decision and proposed pilot | `docs/executive_memo.md` | `docs/chart_spec.md` |
| A · Data quality and KPIs | `docs/kpi_tree.md` | `docs/data_dictionary.md`, `outputs/part_a_results.txt` |
| B · Order patterns and statistical tests | `docs/part_b_findings.md` | `outputs/part_b_results.txt` and the three Part B CSV tables |
| C · Scoring and sensitivity | `docs/part_c_findings.md` | `outputs/part_c_scores.csv`, `outputs/part_c_results.txt` |
| D · AI recommendations and fact-checking | `agent/verification_log.md` | `agent/baseline_run.md`, `agent/run_1.md` |

## Try the Catalog Adviser

The adviser runs in a regular chat using the project’s verified figures. No API key or deployment is needed.

1. Open a fresh chat in a free assistant. Paste the contents of `agent/agent_spec.md` followed by `agent/grounding_pack.md` in **one message**.
2. After the assistant replies **Ready**, ask the question below.
3. Check its scores and stability claims against `outputs/part_c_results.txt`.

> Which three cuisines should Swiggy's category team invest in next, and how sure are we?

The baseline response recommended cuisines outside the dataset. With the grounding pack, the assistant reproduced the shortlist but added confidence labels the scoring method never defined. The verification log explains which claims a reviewer should keep.

---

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

<details>
<summary><strong>How the data was cleaned · seven rules in execution order</strong></summary>

1. Keep the first exact copy in file order so duplicated listings cannot inflate demand.
2. Count defects after deduplication and before repair so repeated copies and later corrections cannot distort the audit.
3. Map city aliases, spelling variants and chain flags to consistent labels so the same business category cannot be split across groups.
4. Freeze valid all-city medians for rating (4.1000), price (INR 370.0000) and orders (278.0000) before replacing any impossible value so extreme errors cannot pull the replacements upward or downward.
5. Compute the all-city nonblank rating mean after those repairs (4.0911 displayed) and fill blanks with its full value to retain real order records while preserving that mean.
6. Restrict the decision to the eight specified cities after imputation so the catalog plan covers only its target markets.
7. Assign Budget below INR 300, Mid from INR 300 to below INR 600, Premium from INR 600 to below INR 1000 and Luxe from INR 1000 upward so every corrected price maps to one comparable band.

</details>

### AI assistance

OpenAI Codex drafted and executed the cleaning, aggregations, tests, scoring and sensitivity code, prepared the written analysis and checked reproducibility. The supplied generator and helpers are unchanged. Signed-out ChatGPT produced the two Part D replies. A human reviewer remains responsible for checking the reasoning and approving any decision.
