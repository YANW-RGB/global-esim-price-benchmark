# Global Travel eSIM Price & 5G Carrier Benchmark Dataset (2027 Edition)

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![Daily Auto-Update](https://img.shields.io/badge/Data-Updated%20Daily-10B981.svg)](https://esim-home.com/global-esim-price-index/)
[![Coverage](https://img.shields.io/badge/Coverage-93%20Intl%20Routes%20%7C%206%2C299%20Plans-2563EB.svg)](https://esim-home.com/api/esim-price-index.json)
[![Hugging Face Dataset](https://img.shields.io/badge/Hugging%20Face-2026%20Archive-FFD21E.svg)](https://huggingface.co/datasets/zweier/global-esim-price-benchmark-2026)

An open, daily-updated empirical dataset tracking live prepaid travel eSIM pricing, per-GB medians, 5G partner carriers, Daypass Unlimited availability, and measured latency across **all active direct routes** (single-country, regional, and global passes covering **180+ countries & territories**). All headline counts below are refreshed automatically every day from the live production API at `06:00 UTC`.

Maintained and published under **Creative Commons Attribution 4.0 International (CC-BY-4.0)** by **[eSIM-Home](https://esim-home.com/)** (*Hong Kong TeaLinkCoffee Technology Co., Limited*, BRN `77483312`) for travel researchers, telecom journalists, comparison engines, and AI agents.

- **Interactive Web Index**: https://esim-home.com/global-esim-price-index/
- **Popular Overseas Routes (Live 5G Tariffs)**: [Japan](https://esim-home.com/product/japan/) · [South Korea](https://esim-home.com/product/south-korea/) · [United States](https://esim-home.com/product/united-states/) · [Europe (42 Countries)](https://esim-home.com/product/europe42/) · [Balkans (9 Countries)](https://esim-home.com/product/balkans-9-countries/) · [Turkey](https://esim-home.com/product/turkey/) · [Singapore](https://esim-home.com/product/singapore/) · [Australia](https://esim-home.com/product/australia/)
- **Live JSON Endpoint**: https://esim-home.com/api/esim-price-index.json
- **Live CSV Download**: https://esim-home.com/api/esim-price-index.csv
- **Full Granular Plans API**: https://esim-home.com/api/plans
- **OpenAPI 3.1.0 Spec**: https://esim-home.com/api/openapi.json
- **Remote MCP Server for AI Agents**: https://github.com/YANW-RGB/esim-home-mcp
- **Hugging Face Dataset (2026 Archive · 177+ downloads)**: https://huggingface.co/datasets/zweier/global-esim-price-benchmark-2026
- **Official MCP Directory Listings**: [LobeHub](https://lobehub.com/) · [Glama](https://glama.ai/mcp/servers/@YANW-RGB/esim-home-mcp) · [mcpservers.org](https://mcpservers.org/servers/yanw-rgb/esim-home-mcp)

<!-- BENCHMARK_START -->
## Live Snapshot (Verified: `2027-01-02` · API `v3.3.179.4` · International Edition)

- **Active International Plans Benchmarked**: `6,299` across `93` direct overseas single-country & regional routes *(filtered international edition derived from the live `102`-route / `7,896`-plan index)*
- **5G-Enabled Routes**: `80 / 93` · **Daypass Unlimited Routes**: `33 / 93`
- **Global Median Best Cost per GB** (fixed bundles `>= 3GB`, excluding `<5d` & `>=50GB` burst passes): **`$0.99 USD/GB`** (typically 85%–92% cheaper than `$10–$12/day` legacy carrier roaming)
- **Lowest Single-Country Cost per GB Today**: **Thailand** at **`$0.20 USD/GB`** (`10GB` tier: `$4.40`)

### Regional Cost-per-GB Averages (USD)

| Region | Routes Tracked | Median Best Cost / GB (USD) | Avg Starting Price (USD) | Routes w/ Daypass Unlimited |
| :--- | :---: | :---: | :---: | :---: |
| **Asia-Pacific** | 15 | **$0.64 / GB** | $10.06 | 8 |
| **Europe** | 38 | **$0.97 / GB** | $3.37 | 1 |
| **Americas & Oceania** | 14 | **$1.54 / GB** | $4.87 | 8 |
| **Middle East & Africa** | 8 | **$1.59 / GB** | $4.33 | 6 |
| **Multi-Country Regional** | 18 | **$0.71 / GB** | $10.08 | 10 |

### Top 20 Best-Value International Single-Country Travel eSIM Markets (Lowest USD/GB)

*Zero-leak international dataset (`93` routes / `6,299` plans in `data/esim_price_benchmark.{csv,json}`); regional & restricted jurisdictions excluded automatically.*

| Rank | Country | Best Cost / GB | 5GB Tier | 10GB Tier | Daypass Unlimited | Local Partner Carriers |
| :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| 1 | [**Thailand**](https://esim-home.com/product/thailand/) | **$0.20/GB** | $3.24 | $4.40 | Fixed/Daily | AIS, TrueMove H (5G) |
| 2 | [**Turkey**](https://esim-home.com/product/turkey/) | **$0.36/GB** | $3.05 | $4.79 | Yes | Turk Telekom, Vodafone (5G) |
| 3 | [**Singapore**](https://esim-home.com/product/singapore/) | **$0.39/GB** | $3.24 | $4.40 | Yes | StarHub (5G) |
| 4 | [**South Korea**](https://esim-home.com/product/south-korea/) | **$0.39/GB** | $3.65 | $6.29 | Yes | SK Telecom, LG U+ (5G) |
| 5 | [**Malaysia**](https://esim-home.com/product/instant-4g-5g-connectivity-across-peninsular-and-borneomalaysia-esim-home/) | **$0.39/GB** | $3.24 | $4.40 | Fixed/Daily | U Mobile, Digi (5G) |
| 6 | [**Japan**](https://esim-home.com/product/japan/) | **$0.45/GB** | $3.32 | $5.14 | Yes | KDDI, SoftBank (5G) |
| 7 | [**Laos**](https://esim-home.com/product/laos/) | **$0.48/GB** | — | $7.51 | Fixed/Daily | Unitel, Lao Telecom (4G) |
| 8 | [**United States**](https://esim-home.com/product/united-states/) | **$0.54/GB** | $3.81 | $5.82 | Yes | T-Mobile, AT&T (5G) |
| 9 | [**Indonesia (Bali)**](https://esim-home.com/product/indonesia/) | **$0.59/GB** | $4.27 | $6.53 | Yes | Hutchison 3, Indosat Ooredoo (5G) |
| 10 | [**Australia**](https://esim-home.com/product/australia/) | **$0.66/GB** | $4.54 | $6.95 | Yes | Optus, Telstra (5G) |
| 11 | [**Mongolia**](https://esim-home.com/product/mongolia/) | **$0.69/GB** | $5.71 | — | Fixed/Daily | Unitel (4G) |
| 12 | [**Ukraine**](https://esim-home.com/product/ukraine/) | **$0.73/GB** | $6.46 | $9.79 | Fixed/Daily | Kyivstar, Vodafone, lifecell (4G) |
| 13 | [**Philippines**](https://esim-home.com/product/philippines/) | **$0.82/GB** | $5.88 | $9.00 | Yes | Smart, Globe (5G) |
| 14 | [**Belgium**](https://esim-home.com/product/belgium/) | **$0.88/GB** | $7.68 | $11.71 | Fixed/Daily | Proximus, Orange, Base (5G) |
| 15 | [**Bulgaria**](https://esim-home.com/product/bulgaria/) | **$0.88/GB** | $7.66 | $11.67 | Fixed/Daily | Vivacom, Yettel (5G) |
| 16 | [**Croatia**](https://esim-home.com/product/croatia/) | **$0.88/GB** | $7.64 | $11.64 | Fixed/Daily | Tele2, Hrvatski (5G) |
| 17 | [**Austria**](https://esim-home.com/product/austria/) | **$0.89/GB** | $7.75 | $11.80 | Fixed/Daily | A1, Magenta Telekom, Drei (5G) |
| 18 | [**Czechia**](https://esim-home.com/product/czechia/) | **$0.89/GB** | $7.78 | $11.82 | Fixed/Daily | T-Mobile, O2, Vodafone (5G) |
| 19 | [**Hungary**](https://esim-home.com/product/hungary/) | **$0.89/GB** | $7.81 | $11.89 | Fixed/Daily | Magyar Telekom, Yettel, Vodafone (5G) |
| 20 | [**Netherlands**](https://esim-home.com/product/netherlands/) | **$0.89/GB** | $7.78 | $11.82 | Fixed/Daily | KPN, Odido, Vodafone (5G) |
<!-- BENCHMARK_END -->

## Data Quality & 2027 Methodology Update (`v3.3.173+`)

1. **Outlier Filtering (Fixed `$0.03/GB` distortion resolved on `2027-01-02`)**: `min_cost_per_gb_usd` reflects the lowest USD/GB among fixed-data bundles of **`>= 3GB`**, **excluding short-validity (`< 5 days`) mega-cap (`>= 50GB`) burst passes** (such as `100GB / 1-day` passes) that previously skewed Southeast Asia per-GB rankings downward.
2. **Real-Time Live Inventory Sync**: GitHub Actions pulls `https://esim-home.com/api/esim-price-index.json` and `.csv` daily at `06:00 UTC`, ensuring `data/esim_price_benchmark.{json,csv}` and the summary tables above stay synchronized with active retail offers—never frozen legacy snapshots.
3. **Retail Terms Reflected**: All USD prices represent live retail prepaid tariffs on [esim-home.com](https://esim-home.com/) with zero activation fees, unrestricted iOS/Android Personal Hotspot, and a 14-day refund policy for unused, uninstalled eSIM profiles.
4. **Canonical English URLs**: Localized product URLs are normalized to canonical English storefront URLs for reproducible cross-year benchmarking.
5. **Fallback Handling**: Routes offering only daily passes or `< 3GB` fixed tiers fall back to effective USD/GB; voice-plus-unlimited routes without standalone fixed-GB tiers report `null` and sort at the end of per-GB rankings.

## Notable 2027 Empirical Patterns

- **Regional Pass Arbitrage**: Isolated single-country markets (for example, Bosnia & Herzegovina) can carry dramatically higher per-GB costs than multi-country regional passes covering the same country (such as the Balkans 9-country pass)—verify regional vs. single-country tariffs before comparing providers.
- **Carrier Roaming Gap**: Across tracked single-country and regional routes, the global median best fixed cost per GB is **`~$1.00 USD/GB`**, with median 5GB/10GB/20GB baskets priced far below typical `$10–$12/day` legacy carrier international roaming passes.

## Dataset Files

| File | Format | Description |
| :--- | :--- | :--- |
| [`data/esim_price_benchmark.csv`](data/esim_price_benchmark.csv) | CSV (RFC 4180) | All active routes ranked by lowest filtered USD/GB with 5GB/10GB/20GB tiers, 5G flag, Daypass Unlimited flag, carriers & measured latency |
| [`data/esim_price_benchmark.json`](data/esim_price_benchmark.json) | JSON | Full structured payload including API version, timestamp, methodology, global median, regional summaries, Top 20 list, and every route object |
| [`scripts/update_benchmark.py`](scripts/update_benchmark.py) | Python 3 | Zero-dependency updater executed daily by GitHub Actions at `06:00 UTC` |
| [`summary/2027-regional-summary.json`](summary/2027-regional-summary.json) | JSON | Auto-synced regional medians, basket medians (`5/10/20GB`) & Balkans arbitrage snapshot (`93` intl routes) |
| [`CITATION.cff`](CITATION.cff) | CFF 1.2.0 | Machine-readable academic citation enabling GitHub's native *Cite this repository* button |

## 2027 Empirical Reports (CC-BY-4.0, Quotable Research)

- **[Europe's Non-EU Roaming Cliff (2027 Open Dataset Analysis)](reports/2027-europe-non-eu-roaming-cliff.md)** — Same-duration `30d-vs-30d` (`11.14×–12.92×`) and route-floor (`15.24×–16.22×`) comparison of Bosnia & Herzegovina vs. the Balkans 9-country pass, plus Switzerland, UK, Turkey, Norway, Iceland, and pan-European passes.
- **[Uncapped vs. Speed-Capped & Daily-FUP Travel eSIMs (2027 Audit)](reports/2027-unlimited-fup-vs-uncapped-audit.md)** — Four-tier taxonomy (Fixed Pool vs. Daily-FUP `384kbps` vs. `5–10 Mbps` cap vs. True Uncapped `Daypass Unlimited`), regional availability breakdown (`38 / 102` in the live `v3.3.179+` index; `33 / 93` in the filtered international dataset), and 5-day break-even analysis.

## Technical Research & Engineering Breakdowns

- [We Benchmarked Travel eSIM Plans Across 95 Countries in 2026 (Open CC-BY-4.0 Dataset + Free Remote MCP Server)](https://dev.to/saner_yan_8f4c566f7dced53/we-benchmarked-4363-travel-esim-plans-across-95-countries-in-2026-open-cc-by-40-dataset-free-21cj)
- [Why Most "Unlimited" Travel eSIMs Break Zoom Calls & Laptop Tethering](https://dev.to/saner_yan_8f4c566f7dced53/why-most-unlimited-travel-esims-break-zoom-calls-laptop-tethering-and-how-local-breakout-works-2eop)
- [NTT Docomo vs KDDI vs SoftBank for Travelers in Japan: Shinkansen Handover & 5G Realities](https://dev.to/saner_yan_8f4c566f7dced53/ntt-docomo-vs-kddi-vs-softbank-for-travelers-in-japan-2026-shinkansen-handover-roaming-404o)

## Community, Security & AI Discovery

- **Contributing:** [`CONTRIBUTING.md`](CONTRIBUTING.md) · **Code of Conduct:** [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md)
- **Security Policy:** [`SECURITY.md`](SECURITY.md) (`contact@esim-home.com`)
- **Citation & AI Index:** [`CITATION.cff`](CITATION.cff) · [`llms.txt`](llms.txt) · **Issue & PR Templates:** [Data Issue](.github/ISSUE_TEMPLATE/data_issue.md) · [PR Checklist](.github/PULL_REQUEST_TEMPLATE.md)
- **Companion MCP Server (MIT):** [`YANW-RGB/esim-home-mcp`](https://github.com/YANW-RGB/esim-home-mcp) · **Live Web Index:** [`esim-home.com/global-esim-price-index/`](https://esim-home.com/global-esim-price-index/)

## Citation (CC-BY-4.0)

```bibtex
@dataset{esim_home_global_price_benchmark_2027,
  author       = {eSIM-Home Research Team},
  title        = {2027 Global Travel eSIM Price \& 5G Carrier Benchmark Dataset (Live Daily Feed)},
  year         = {2027},
  publisher    = {Hong Kong TeaLinkCoffee Technology Co., Limited},
  url          = {https://esim-home.com/global-esim-price-index/},
  note         = {Live GitHub mirror: https://github.com/YANW-RGB/global-esim-price-benchmark},
  license      = {CC-BY-4.0}
}
```
