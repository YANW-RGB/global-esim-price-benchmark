#!/usr/bin/env python3
"""Daily updater for the 2027 Global Travel eSIM Price & 5G Carrier Benchmark Dataset (CC-BY-4.0)."""
import json
import os
import re
import urllib.request

JSON_URL = "https://esim-home.com/api/esim-price-index.json"
CSV_URL = "https://esim-home.com/api/esim-price-index.csv"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOC_RE = re.compile(r"https://esim-home\.com/(?:zh|ja|ko|de|es|it|ru|ar)/product/")
EXCL_OVERSEAS_RE = re.compile(r"\b(?:china|hong kong|macau|macao|taiwan|russia|belarus|global|orange world|balkans|caribbean|scandinavia|gcc|mena|latam)\b", re.I)


def is_international_single_country(dest: dict) -> bool:
    """Keep overseas single-country routes only for the public README Top-20 table."""
    if dest.get("region") == "regional":
        return False
    if int(dest.get("countries_covered") or 0) != 1:
        return False
    if dest.get("min_cost_per_gb_usd") is None:
        return False
    blob = f"{dest.get('slug', '')} {dest.get('name', '')}"
    return not EXCL_OVERSEAS_RE.search(blob)


def fetch_text(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "GlobalEsimBenchmarkBot/2.0"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return resp.read().decode("utf-8")


def main() -> None:
    os.makedirs(os.path.join(ROOT, "data"), exist_ok=True)
    raw_json = LOC_RE.sub("https://esim-home.com/product/", fetch_text(JSON_URL))
    raw_csv = LOC_RE.sub("https://esim-home.com/product/", fetch_text(CSV_URL))
    idx = json.loads(raw_json)
    dest_count = int(idx.get("total_destinations", 0))
    plan_count = int(idx.get("total_plans", 0))
    assert dest_count >= 90, f"Unexpected destination count: {dest_count}"
    assert plan_count >= 1000, f"Unexpected plan count: {plan_count}"

    with open(os.path.join(ROOT, "data", "esim_price_benchmark.json"), "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(idx, ensure_ascii=False, indent=2) + "\n")
    with open(os.path.join(ROOT, "data", "esim_price_benchmark.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write(raw_csv.replace("\r\n", "\n"))

    gen_date = idx["generated_at"][:10]
    api_ver = idx.get("version", "live")
    routes_5g = sum(1 for d in idx["destinations"] if d.get("has_5g"))
    routes_unl = sum(1 for d in idx["destinations"] if d.get("has_unlimited"))

    reg_lines = [
        "| Region | Routes Tracked | Median Best Cost / GB (USD) | Avg Starting Price (USD) | Routes w/ Daypass Unlimited |",
        "| :--- | :---: | :---: | :---: | :---: |",
    ]
    for ra in idx["regional_averages"]:
        reg_lines.append(
            f"| **{ra['region_label']}** | {ra['destinations']} | **${ra['median_cost_per_gb_usd']:.2f} / GB** | ${ra['avg_min_price_usd']:.2f} | {ra['unlimited_routes']} |"
        )

    top_lines = [
        "| Rank | Country | Best Cost / GB | 5GB Tier | 10GB Tier | Daypass Unlimited | Local Partner Carriers |",
        "| :---: | :--- | :---: | :---: | :---: | :---: | :--- |",
    ]
    top_int = sorted(
        (d for d in idx["destinations"] if is_international_single_country(d)),
        key=lambda d: (float(d["min_cost_per_gb_usd"]), float(d.get("avg_cost_per_gb_usd") or 999.0)),
    )[:20]
    for i, tv in enumerate(top_int, 1):
        p5 = f"${tv['price_5gb_usd']:.2f}" if tv["price_5gb_usd"] is not None else "—"
        p10 = f"${tv['price_10gb_usd']:.2f}" if tv["price_10gb_usd"] is not None else "—"
        unl = "Yes" if tv["has_unlimited"] else "Fixed/Daily"
        top_lines.append(
            f"| {i} | [**{tv['name']}**]({tv['url']}) | **${tv['min_cost_per_gb_usd']:.2f}/GB** | {p5} | {p10} | {unl} | {tv['top_carriers']} |"
        )

    section = (
        f"<!-- BENCHMARK_START -->\n"
        f"## Live Snapshot (Verified: `{gen_date}` · API `v{api_ver}`)\n\n"
        f"- **Total Active Retail Plans Benchmarked**: `{plan_count:,}` across `{dest_count}` direct routes (`180+` countries & territories)\n"
        f"- **5G-Enabled Routes**: `{routes_5g} / {dest_count}` · **Daypass Unlimited Routes**: `{routes_unl} / {dest_count}`\n"
        f"- **Global Median Best Cost per GB** (fixed bundles `>= 3GB`, excluding `<5d` & `>=50GB` burst passes): **`${idx['global_median_cost_per_gb_usd']:.2f} USD/GB`** (typically 85%–92% cheaper than `$10–$12/day` legacy carrier roaming)\n"
        f"- **Lowest Single-Country Cost per GB Today**: **{idx['cheapest_single_country']['name']}** at **`${idx['cheapest_single_country']['min_cost_per_gb_usd']:.2f} USD/GB`** (`10GB` tier: `${idx['cheapest_single_country']['price_10gb_usd']:.2f}`)\n\n"
        f"### Regional Cost-per-GB Averages (USD)\n\n"
        + "\n".join(reg_lines)
        + "\n\n### Top 20 Best-Value International Single-Country Travel eSIM Markets (Lowest USD/GB)\n\n"
        + f"*Filtered to overseas single-country routes (excluding Greater China and sanctioned jurisdictions); full live {dest_count}-route index remains available in `data/esim_price_benchmark.{{csv,json}}`.*\n\n"
        + "\n".join(top_lines)
        + "\n<!-- BENCHMARK_END -->"
    )

    readme_path = os.path.join(ROOT, "README.md")
    if os.path.exists(readme_path):
        with open(readme_path, "r", encoding="utf-8") as f:
            old_md = f.read()
        new_md = re.sub(r"<!-- BENCHMARK_START -->.*?<!-- BENCHMARK_END -->", section, old_md, flags=re.S)
        new_md = re.sub(
            r"https://img\.shields\.io/badge/Coverage-[^)]+",
            f"https://img.shields.io/badge/Coverage-{dest_count}%20Routes%20%7C%20{plan_count:,}%20Plans-2563EB.svg".replace(",", "%2C"),
            new_md,
        )
        with open(readme_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(new_md)

    print(f"Updated benchmark: {plan_count} plans / {dest_count} routes / v{api_ver} ({gen_date})")


if __name__ == "__main__":
    main()
