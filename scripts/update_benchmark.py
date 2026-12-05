#!/usr/bin/env python3
"""Daily updater for the Global Travel eSIM Price & 5G Carrier Benchmark Dataset (CC-BY-4.0)."""
import json
import os
import re
import urllib.request

JSON_URL = "https://esim-home.com/api/esim-price-index.json"
CSV_URL = "https://esim-home.com/api/esim-price-index.csv"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def fetch_text(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "GlobalEsimBenchmarkBot/1.0"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return resp.read().decode("utf-8")


def main() -> None:
    os.makedirs(os.path.join(ROOT, "data"), exist_ok=True)
    raw_json = re.sub(r"https://esim-home\\.com/(?:zh|ja|ko|de|es|it|ru|ar)/product/", "https://esim-home.com/product/", fetch_text(JSON_URL))
    raw_csv = re.sub(r"https://esim-home\\.com/(?:zh|ja|ko|de|es|it|ru|ar)/product/", "https://esim-home.com/product/", fetch_text(CSV_URL))
    idx = json.loads(raw_json)
    assert idx.get("total_destinations", 0) >= 90, "Unexpected destination count"

    with open(os.path.join(ROOT, "data", "esim_price_benchmark.json"), "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(idx, ensure_ascii=False, indent=2) + "\n")
    with open(os.path.join(ROOT, "data", "esim_price_benchmark.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write(raw_csv.replace("\r\n", "\n"))

    gen_date = idx["generated_at"][:10]
    reg_lines = [
        "| Region | Destinations Tracked | Median Best Cost / GB (USD) | Avg Starting Price (USD) | Routes w/ Zero-FUP Unlimited |",
        "| :--- | :---: | :---: | :---: | :---: |",
    ]
    for ra in idx["regional_averages"]:
        reg_lines.append(
            f"| **{ra['region_label']}** | {ra['destinations']} | **${ra['median_cost_per_gb_usd']:.2f} / GB** | ${ra['avg_min_price_usd']:.2f} | {ra['unlimited_routes']} |"
        )

    top_lines = [
        "| Rank | Country | Best Cost / GB | 5GB Tier | 10GB Tier | Zero-FUP Unlimited | Local Tier-1 Carriers |",
        "| :---: | :--- | :---: | :---: | :---: | :---: | :--- |",
    ]
    for i, tv in enumerate(idx["top_20_best_value"], 1):
        p5 = f"${tv['price_5gb_usd']:.2f}" if tv["price_5gb_usd"] is not None else "—"
        p10 = f"${tv['price_10gb_usd']:.2f}" if tv["price_10gb_usd"] is not None else "—"
        unl = "Yes" if tv["has_unlimited"] else "Fixed/Daily"
        top_lines.append(
            f"| {i} | [**{tv['name']}**]({tv['url']}) | **${tv['min_cost_per_gb_usd']:.2f}/GB** | {p5} | {p10} | {unl} | {tv['top_carriers']} |"
        )

    section = (
        f"<!-- BENCHMARK_START -->\n"
        f"## Key Findings (Last Verified: `{gen_date}`)\n\n"
        f"- **Total Active Retail Plans Benchmarked**: `{idx['total_plans']:,}` across `{idx['total_destinations']}` routes\n"
        f"- **Global Median Best Cost per GB (Fixed Bundles >= 3GB)**: **`${idx['global_median_cost_per_gb_usd']:.2f} USD/GB`** (85%–92% cheaper than `$10–$12/day` legacy carrier international roaming)\n"
        f"- **Lowest Single-Country Cost per GB Today**: **{idx['cheapest_single_country']['name']}** at **`${idx['cheapest_single_country']['min_cost_per_gb_usd']:.2f} USD/GB`**\n\n"
        f"### Regional Cost-per-GB Averages (USD)\n\n"
        + "\n".join(reg_lines)
        + "\n\n### Top 20 Best-Value Single-Country Travel eSIM Markets (Lowest USD/GB)\n\n"
        + "\n".join(top_lines)
        + "\n<!-- BENCHMARK_END -->"
    )

    readme_path = os.path.join(ROOT, "README.md")
    if os.path.exists(readme_path):
        with open(readme_path, "r", encoding="utf-8") as f:
            old_md = f.read()
        new_md = re.sub(r"<!-- BENCHMARK_START -->.*?<!-- BENCHMARK_END -->", section, old_md, flags=re.S)
        with open(readme_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(new_md)

    print(f"Updated benchmark: {idx['total_plans']} plans / {idx['total_destinations']} routes ({gen_date})")


if __name__ == "__main__":
    main()
