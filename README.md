# US Metro Building Permits Open-Data Dataset (2026)

![18-Metro US Building Permit Valuations](charts/parcelpermit-18-metro-permit-valuations-1200x675.png)

Normalized 18-metro snapshot of recent municipal building permit filings pulled directly from public U.S. city and county Socrata and ArcGIS FeatureServer APIs. This repository ships both the original `2026-12-01` UTC summary (`data/metro-permits.csv`: `648` source rows, `644` distinct permits issued `2026-11-05` to `2026-12-01`) and the expanded `2026-12-19` UTC editorial sample (`data/parcelpermit-2026-us-metros-editorial-sample.csv`: `1,800` fresh filings across `18` metros, `$925.69M` raw disclosed valuation, `email_leaks=0`, `phone_leaks=0`).

Canonical study and interactive charts: [2026 US Metro Building Permit Study](https://parcelpermit.com/studies/us-metro-building-permits-2026)

Live CSV source endpoint: `https://parcelpermit.com/api/studies/metro-permits.csv`

## Sample Totals (`2026-12-19` v1.1.0 Editorial Sample)

- `18` U.S. metros (`100` fresh municipal filings per metro = `1,800` total rows, fetched `2026-12-19T17:01:07+00:00`)
- `1,287` rows with disclosed construction valuation above `$1` (`$925,688,376.74` raw reported USD)
- **Fort Worth `9.6x` parent-valuation deduplication note:** Across Fort Worth's `64` valued permits, only `11` unique dollar amounts appeared. Master-project budgets were repeated across child permits (`56` repeated rows totaling `$478,472,052.00`), pushing the naive raw sum to `$482,297,404.00` compared with `$50,201,354.00` in unique-project valuation (`9.6x` inflation from naive `SUM(estimated_cost_usd)`). Always deduplicate child-permit parent valuations by `(metro_slug, rounded_cost, normalized_address_prefix)` before summing city totals.
- **Missing valuation feeds & placeholder medians:** Dallas (`e7gq-4sah`), Phoenix / Maricopa (`Building_Permits_(view)/FeatureServer/0`), and Washington, DC (`FEEDS/DCRA/FeatureServer/18`) returned `0` rows above `$1` in their 100-row slices. Austin returned `6` rows above `$1` including five `$4.00` placeholder rows and one `$8,000,000` commercial project, yielding a raw median of `$4.00`.
- **7-tag trade mix:** Commercial Buildout accounted for `73.5%` of disclosed USD (`$680,773,733.44`) on `15.2%` of filings (`273` of `1,800`).
- **Privacy verification:** Automated scan on both new CSVs confirmed `0` email addresses, `0` phone numbers, and `0` SSNs. Note that verbatim municipal strings in `permit_type_raw` and `work_description` retain upstream city punctuation untouched.

## Baseline Sample Totals (`2026-12-01` v1.0.0 Pull)

- `18` U.S. metros with direct municipal open-data source IDs and URLs in every row
- `648` raw municipal source rows deduplicated to `644` distinct permits
- `432` permits with usable disclosed construction valuation (`> $1`, excluding blank, zero, `$1`, and Austin `$4` placeholder sums)
- `212` permits without usable disclosed valuation (`0` conflicting valuations in this pull)

## Related Live Guides & Remote MCP

- Municipal API guide: [Municipal Building Permit APIs Across 20 US Metros](https://parcelpermit.com/guides/municipal-building-permit-apis-20-metros)
- Remote MCP setup guide: [Building Permit Remote MCP Server Guide](https://parcelpermit.com/guides/building-permit-remote-mcp-server)
- Exclusive metro feeds: [Exclusive Trade Metro Feed](https://parcelpermit.com/exclusive-trade-metro-feed)
- Commercial trade hubs: [Commercial TI Leads](https://parcelpermit.com/commercial-ti-leads) | [Solar Permit Leads](https://parcelpermit.com/solar-permit-leads) | [Commercial Roofing Permit Leads](https://parcelpermit.com/commercial-roofing-permit-leads)
- Live MCP & API documentation: [parcelpermit.com/docs](https://parcelpermit.com/docs)
- Remote MCP endpoint (Streamable HTTP, read-only): `https://parcelpermit.com/mcp`
- Google A2A Agent Card (live JSON): `https://parcelpermit.com/.well-known/agent.json`
- Companion MIT MCP connector repo: [StoicEnso/parcelpermit-mcp](https://github.com/StoicEnso/parcelpermit-mcp)

## Official Mirrors

- Kaggle (CC BY 4.0): [US Metro Building Permits Dataset (2026)](https://www.kaggle.com/datasets/ihusan00/us-metro-building-permits-dataset-2026)

## Video Walkthroughs

Channel: [ParcelPermit on YouTube (`@ParcelPermitApp`)](https://www.youtube.com/channel/UCCuKNoPJjGQOBPkbhyMf8uw)

- [Best Building Permit Lead Databases Across 20 US Metros (2027)](https://youtu.be/90TuHS3bO3o) (20-metro schema comparison, free `/leads` lookup, Remote MCP connector, and open dataset overview)
- [Find Fresh $100k+ Contractor Permits Before Competitors #shorts](https://youtube.com/shorts/OQeLNI16EPE) (60-second Short covering fresh municipal permit filings and free `/leads` search)

## File Inventory

| File | Description |
| :- | :- |
| `charts/parcelpermit-18-metro-permit-valuations-1200x675.png` | 18-metro disclosed valuation and Fort Worth deduplication chart (1200x675 PNG) |
| `data/parcelpermit-2026-us-metros-editorial-sample.csv` | 1,800-row zero-PII editorial sample across 18 US metros (`100` rows per metro, `2026-12-19` UTC) |
| `data/parcelpermit-2026-us-metros-summary.csv` | 18-metro summary table matching the `2026-12-19` editorial sample (raw totals, medians, categories, trades) |
| `data/metro-permits.csv` | Original `2026-12-01` 18-metro normalized summary with valuation counts, signal tags, and source URLs |
| `scripts/analyze.py` | Zero-dependency Python script summarizing permit counts, valuation coverage, and medians |
| `LICENSE` | Creative Commons Attribution 4.0 International (CC BY 4.0) |

## Schema (`data/parcelpermit-2026-us-metros-editorial-sample.csv`)

Columns: `metro_slug`, `metro`, `permit_number`, `issue_date`, `applied_date`, `status`, `category`, `trade_tag`, `estimated_cost_usd`, `address`, `zip_code`, `permit_type_raw`, `work_description`, `source_platform`, `source_dataset_id`, `official_source_url`, `snapshot_fetched_at_utc`.

## Schema (`data/parcelpermit-2026-us-metros-summary.csv`)

Columns: `metro_slug`, `metro`, `rows`, `first_date`, `last_date`, `rows_with_valuation_gt_1`, `total_reported_usd`, `median_reported_usd`, `top_categories`, `top_trades`, `source_platform`, `source_dataset_id`.

## Schema (`data/metro-permits.csv`)

| Column | Type | Description |
| :- | :- | :- |
| `metro_slug` | string | Stable metro identifier |
| `metro` | string | City or county metro label |
| `source_rows` | integer | Raw municipal rows retained in the pull (up to `36` per metro) |
| `distinct_permits` | integer | Deduplicated permit count within metro and dataset |
| `first_issue_date` | string (`YYYY-MM-DD`) | Earliest issue date in the metro sample |
| `last_issue_date` | string (`YYYY-MM-DD`) | Latest issue date in the metro sample |
| `permits_with_valuation` | integer | Distinct permits with usable disclosed construction value |
| `permits_without_valuation` | integer | Distinct permits lacking usable valuation |
| `permits_with_conflicting_valuations` | integer | Permits with conflicting amounts across duplicate rows |
| `reported_total_usd` | float (nullable) | Sum of disclosed construction values in USD |
| `reported_median_usd` | float (nullable) | Median disclosed construction value in USD |
| `valuation_note` | string | Open-data field caveat (for example placeholder values) |
| `commercial_signals` | integer | Filings matching commercial scope or buildout tags |
| `residential_signals` | integer | Filings matching residential tags |
| `solar_signals` | integer | Filings explicitly referencing solar or photovoltaic work (excludes EV-only) |
| `roofing_signals` | integer | Filings matching roofing scope or tags |
| `work_categories_with_counts` | string | Pipe-delimited normalized work category counts |
| `source_dataset_ids` | string | Municipal Socrata 4x4 or ArcGIS FeatureServer identifier |
| `source_urls` | string | Direct municipal open-data portal endpoint URL(s) |
| `retrieved_at_utc` | string (ISO-8601) | Retrieval timestamp in UTC |

## Methodology & Open-Data Field Notes

- Pull retained up to `36` recent records per participating metro on `2026-12-01` UTC, prioritizing newer issue dates and records carrying named filing parties and reported valuations.
- A distinct permit is keyed by permit number within its metro and publishing dataset (multiple address rows can share one permit number, such as in San Francisco).
- Valuation summaries include declared or estimated construction amounts above `$1`, excluding blanks, zeros, `$1` placeholders, permit fees, and Austin's `$4` entries (each sums four `$1` component placeholders).
- Sample snapshot intended for inspecting filing structure and open-data field completeness across incompatible Socrata and ArcGIS schemas. It does not represent citywide annual volumes or market shares.

## Quick Start (Python)

```python
import csv

with open("data/metro-permits.csv", newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

print(len(rows), "metros,", sum(int(r["distinct_permits"]) for r in rows), "distinct permits")
```

Run the included summary script:

```bash
python3 scripts/analyze.py
```

## Citation & License

Licensed under [CC BY 4.0](LICENSE). Upstream municipal open-data feeds remain subject to each city or county portal's terms.

Cite as:

> ParcelPermit (Luli Labs Limited). *2026 US Metro Building Permit Study*. Published Dec 2, 2026. Municipal records retrieved Dec 1, 2026. https://parcelpermit.com/studies/us-metro-building-permits-2026

Maintained by Luli Labs Limited (UK Company No. 16050221). Independent platform, not affiliated with or endorsed by any municipality.
