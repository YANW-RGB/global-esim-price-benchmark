# Contributing to Global Travel eSIM Price Benchmark

Thank you for helping improve this open `CC-BY-4.0` international travel eSIM dataset (`YANW-RGB/global-esim-price-benchmark`).

## Data Integrity Rules

- **Automated data files are bot-maintained:** Do not manually edit `data/esim_price_benchmark.csv`, `data/esim_price_benchmark.json`, `summary/2027-regional-summary.json`, or the `<!-- BENCHMARK_START -->` ... `<!-- BENCHMARK_END -->` table in `README.md`. They are refreshed daily at `06:00 UTC` by `.github/workflows/daily-update.yml` via `scripts/update_benchmark.py`.
- **International edition scope:** Published datasets strictly retain overseas routes (`93` routes / `6,299` plans as of `2027-01-02`, filtered from the live `102`-route / `7,896`-plan `esim-home.com` index). Excluded routes enforced fail-closed in `scripts/update_benchmark.py` must never be re-introduced.
- **Methodology changes:** Open an issue first if proposing changes to the `>= 3GB` / non-burst outlier filter or basket calculations (`5GB`, `10GB`, `20GB`).

## Local Checks (Offline)

```bash
python -m py_compile scripts/update_benchmark.py
```

- Keep `CITATION.cff` synchronized when releasing a new tagged snapshot.
- Never commit API secrets, tokens, affiliate codes, or tracking query parameters.
- Cross-referenced AI tool server: [`YANW-RGB/esim-home-mcp`](https://github.com/YANW-RGB/esim-home-mcp).
