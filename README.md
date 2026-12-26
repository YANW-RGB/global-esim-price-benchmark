# Global Travel eSIM Price & 5G Carrier Benchmark Dataset (2026)

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![Daily Auto-Update](https://img.shields.io/badge/Data-Updated%20Daily-10B981.svg)](https://esim-home.com/global-esim-price-index/)
[![Routes Tracked](https://img.shields.io/badge/Destinations-115%20Destinations%20(180%2B%20Countries)-2563EB.svg)](https://esim-home.com/api/esim-price-index.json)
[![Hugging Face Dataset](https://img.shields.io/badge/Hugging%20Face-Dataset%20Parquet-FFD21E.svg)](https://huggingface.co/datasets/zweier/global-esim-price-benchmark-2026)

An open, daily-updated empirical dataset benchmarking **8,252 live prepaid eSIM offers** across **115 single-country, regional, and global destinations** (180+ countries & territories).

Maintained and published under **Creative Commons Attribution 4.0 (CC-BY-4.0)** by **[eSIM-Home](https://esim-home.com/)** (*Hong Kong TeaLinkCoffee Technology Co., Limited*, BRN `77483312`) for travel researchers, telecom journalists, comparison engines, and AI search agents.

- **Interactive Web Index**: https://esim-home.com/global-esim-price-index/
- **Live JSON Endpoint**: https://esim-home.com/api/esim-price-index.json
- **Live CSV Download**: https://esim-home.com/api/esim-price-index.csv
- **Full Granular Plans API (8,252 Live Prepaid eSIM Offers, No-Ref OpenAPI v1.1.1)**: https://esim-home.com/api/plans
- **Remote MCP Server for AI Agents**: https://github.com/YANW-RGB/esim-home-mcp
- **Hugging Face Dataset (Parquet Viewer)**: https://huggingface.co/datasets/zweier/global-esim-price-benchmark-2026
- **Official MCP Directory Listing**: https://mcpservers.org/servers/yanw-rgb/esim-home-mcp


<!-- BENCHMARK_START -->
## Key Findings (Last Verified: `2026-12-26`)

- **Total Active Retail Plans Benchmarked**: `8,188` across `105` routes
- **Global Median Best Cost per GB (Fixed Bundles >= 3GB)**: **`$1.00 USD/GB`** (85%–92% cheaper than `$10–$12/day` legacy carrier international roaming)
- **Lowest Single-Country Cost per GB Today**: **Malaysia** at **`$0.03 USD/GB`**

### Regional Cost-per-GB Averages (USD)

| Region | Destinations Tracked | Median Best Cost / GB (USD) | Avg Starting Price (USD) | Routes w/ Zero-FUP Unlimited |
| :--- | :---: | :---: | :---: | :---: |
| **Asia-Pacific** | 19 | **$0.49 / GB** | $8.27 | 12 |
| **Europe** | 41 | **$0.98 / GB** | $3.36 | 2 |
| **Americas & Oceania** | 14 | **$1.71 / GB** | $4.72 | 8 |
| **Middle East & Africa** | 8 | **$1.79 / GB** | $4.13 | 6 |
| **Multi-Country Regional** | 23 | **$1.42 / GB** | $11.20 | 10 |

### Top 20 Best-Value Single-Country Travel eSIM Markets (Lowest USD/GB)

| Rank | Country | Best Cost / GB | 5GB Tier | 10GB Tier | Zero-FUP Unlimited | Local Tier-1 Carriers |
| :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| 1 | [**Malaysia**](https://esim-home.com/product/instant-4g-5g-connectivity-across-peninsular-and-borneomalaysia-esim-home/) | **$0.03/GB** | $3.24 | $4.40 | Fixed/Daily | U Mobile, Digi (5G) |
| 2 | [**Singapore**](https://esim-home.com/product/singapore/) | **$0.03/GB** | $3.24 | $4.40 | Yes | StarHub (5G) |
| 3 | [**Thailand**](https://esim-home.com/product/thailand/) | **$0.03/GB** | $3.24 | $4.40 | Fixed/Daily | AIS, TrueMove H (5G) |
| 4 | [**Turkey**](https://esim-home.com/product/turkey/) | **$0.35/GB** | $2.49 | $4.15 | Yes | Turk Telekom, Vodafone (5G) |
| 5 | [**South Korea**](https://esim-home.com/product/south-korea/) | **$0.39/GB** | $2.82 | $4.15 | Yes | SK Telecom, LG U+ (5G) |
| 6 | [**China Mainland**](https://esim-home.com/product/china-esim/) | **$0.42/GB** | $3.41 | $4.69 | Yes | China Mobile (5G) |
| 7 | [**Japan**](https://esim-home.com/product/japan/) | **$0.43/GB** | $3.32 | $5.14 | Yes | KDDI, SoftBank (5G) |
| 8 | [**Laos**](https://esim-home.com/product/laos/) | **$0.48/GB** | — | $7.51 | Fixed/Daily | Unitel, Lao Telecom (4G) |
| 9 | [**Taiwan**](https://esim-home.com/product/taiwan/) | **$0.49/GB** | $4.33 | $6.20 | Yes | Chunghwa Telecom (5G) |
| 10 | [**United States**](https://esim-home.com/product/united-states/) | **$0.54/GB** | $3.81 | $5.82 | Yes | T-Mobile, AT&T (5G) |
| 11 | [**Indonesia (Bali)**](https://esim-home.com/product/indonesia/) | **$0.55/GB** | $4.27 | $6.53 | Yes | Hutchison 3, Indosat Ooredoo (5G) |
| 12 | [**Australia**](https://esim-home.com/product/australia/) | **$0.64/GB** | $4.54 | $6.95 | Yes | Optus, Telstra (5G) |
| 13 | [**Mongolia**](https://esim-home.com/product/mongolia/) | **$0.69/GB** | $5.71 | — | Fixed/Daily | Unitel (4G) |
| 14 | [**Ukraine**](https://esim-home.com/product/ukraine/) | **$0.73/GB** | $6.46 | $9.79 | Fixed/Daily | Kyivstar, Vodafone, lifecell (4G) |
| 15 | [**Philippines**](https://esim-home.com/product/philippines/) | **$0.77/GB** | $5.84 | $9.00 | Yes | Smart, Globe (5G) |
| 16 | [**France**](https://esim-home.com/product/france/) | **$0.80/GB** | $6.66 | $9.94 | Fixed/Daily | Orange, SFR, Bouygues Telecom (5G) |
| 17 | [**Germany**](https://esim-home.com/product/germany/) | **$0.80/GB** | $6.46 | $9.59 | Fixed/Daily | O2, Telekom (5G) |
| 18 | [**United Kingdom**](https://esim-home.com/product/united-kingdom/) | **$0.80/GB** | $6.74 | $10.45 | Fixed/Daily | EE, Vodafone, O2 (5G) |
| 19 | [**Belgium**](https://esim-home.com/product/belgium/) | **$0.88/GB** | $7.68 | $11.71 | Fixed/Daily | Proximus, Orange, Base (5G) |
| 20 | [**Bulgaria**](https://esim-home.com/product/bulgaria/) | **$0.88/GB** | $7.66 | $11.67 | Fixed/Daily | Vivacom, Yettel (5G) |
<!-- BENCHMARK_END -->

### 2026-12-11 Catalog Expansion (`115` Destinations / `8,252` Live Prepaid eSIM Offers)

The benchmark expanded from 95 routes / 4,363 plans to **115 destinations** and **8,252 live prepaid eSIM offers**, adding major multi-country regional, voice-enabled, and long-validity global passes:

- [**Europe 42 Countries**](https://esim-home.com/product/europe42/) — Pan-European 5G/4G multi-network coverage across 42 countries
- [**Southeast Asia 5 Countries**](https://esim-home.com/product/southeast-asia-5-countries/) — Single-eSIM multi-country coverage across Singapore, Malaysia, Thailand, Indonesia, and Vietnam
- [**Asia 11 Countries**](https://esim-home.com/product/asia-11-countries/) — Multi-country Asia-Pacific travel pass across 11 key destinations
- [**Global 72 Countries 365-Day**](https://esim-home.com/product/global-72-countries/) — Long-validity 365-day global roaming eSIM spanning 72 countries
- [**Europe Orange Holiday Voice**](https://esim-home.com/product/europe-orange-holiday/) — European Orange Holiday plan with voice calls, SMS, and high-speed data
- [**MENA 8 Countries**](https://esim-home.com/product/middle-east-north-africa-8/) — Regional Middle East & North Africa coverage across 8 countries

## Dataset Files

| File | Format | Description |
| :--- | :--- | :--- |
| [`data/esim_price_benchmark.csv`](data/esim_price_benchmark.csv) | CSV (RFC 4180) | All 115 destinations ranked by lowest USD/GB with 5GB/10GB/20GB prices, 5G flag, zero-FUP unlimited flag, carriers & latency |
| [`data/esim_price_benchmark.json`](data/esim_price_benchmark.json) | JSON | Full structured dataset including methodology, global median, regional summaries, Top 20 list, and all 115 destination objects |
| [`scripts/update_benchmark.py`](scripts/update_benchmark.py) | Python 3 | Zero-dependency updater executed daily by GitHub Actions at `06:00 UTC` |

## Methodology

1. Prices reflect live retail USD tariffs on [esim-home.com](https://esim-home.com/) with zero activation fees, unrestricted iOS/Android Personal Hotspot, and a 14-day unused refund policy.
2. `best_cost_per_gb_usd` measures the lowest USD/GB among fixed-allowance bundles of at least `3GB` (preventing tiny `0.5GB` starter packs from distorting per-GB comparisons).
3. Partner carrier lists and 5G/4G technology flags are normalized to official local MNO names (`NTT Docomo`, `KDDI au`, `SoftBank`, `AT&T`, `T-Mobile`, `Vodafone`, `Orange`, `Swisscom`, `KT`, `Singtel`, `Turkcell`, etc.).

## Technical Research & Engineering Breakdowns

- [We Benchmarked 4,363 Travel eSIM Plans Across 95 Countries in 2026 (Open CC-BY-4.0 Dataset + Free Remote MCP Server)](https://dev.to/saner_yan_8f4c566f7dced53/we-benchmarked-4363-travel-esim-plans-across-95-countries-in-2026-open-cc-by-40-dataset-free-21cj)
- [Why Most "Unlimited" Travel eSIMs Break Zoom Calls & Laptop Tethering (2026)](https://dev.to/saner_yan_8f4c566f7dced53/why-most-unlimited-travel-esims-break-zoom-calls-laptop-tethering-and-how-local-breakout-works-2eop)
- [How International Roaming eSIMs Bypass Firewalls & Cut Latency in China, Japan, and Europe (2026)](https://dev.to/saner_yan_8f4c566f7dced53/how-international-roaming-esims-bypass-firewalls-cut-latency-in-china-japan-and-europe-2026-1nek)
- [NTT Docomo vs KDDI vs SoftBank for Travelers in Japan (2026): Shinkansen Handover & 5G Realities](https://dev.to/saner_yan_8f4c566f7dced53/ntt-docomo-vs-kddi-vs-softbank-for-travelers-in-japan-2026-shinkansen-handover-roaming-404o)
- [Saudi Arabia & UAE 5G Travel eSIMs in 2026: stc vs Mobily vs Zain, Dubai DXB & Haramain Rail Routing](https://dev.to/saner_yan_8f4c566f7dced53/saudi-arabia-uae-5g-travel-esims-in-2026-stc-vs-mobily-vs-zain-dubai-dxb-haramain-rail-routing-1ce5) — live carrier telemetry for [Saudi Arabia 5G eSIM](https://esim-home.com/product/saudi/) ([العربية](https://esim-home.com/ar/product/saudi/)) and [Dubai / GCC 5G Guide](https://esim-home.com/middle-east-uae-esim-guide/).

## Citation (CC-BY-4.0)

```bibtex
@dataset{esim_home_global_price_benchmark_2026,
  author       = {eSIM-Home Research Team},
  title        = {2026 Global 115-Destination Travel eSIM Price & 5G Carrier Benchmark Dataset},
  year         = {2026},
  publisher    = {Hong Kong TeaLinkCoffee Technology Co., Limited},
  url          = {https://esim-home.com/global-esim-price-index/},
  license      = {CC-BY-4.0}
}
```
