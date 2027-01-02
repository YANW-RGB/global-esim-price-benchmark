# Security Policy

## Scope

This repository publishes static `CC-BY-4.0` pricing benchmark data (CSV, JSON, and Markdown reports) alongside a zero-dependency Python updater (`scripts/update_benchmark.py`) that reads only public HTTPS JSON endpoints on `https://esim-home.com`.

- Zero user credentials, API secrets, or payment data are processed or stored.
- Automated updates run inside GitHub Actions using standard repository contents permissions only.

## Reporting a Vulnerability or Data Integrity Issue

- **Security vulnerabilities:** Please email **`contact@esim-home.com`** with subject `[SECURITY] global-esim-price-benchmark` and reproduction steps. Do not open public issues for undisclosed vulnerabilities.
- **Data anomalies or broken links:** Open a [Data Issue](https://github.com/YANW-RGB/global-esim-price-benchmark/issues) or email `contact@esim-home.com`.
