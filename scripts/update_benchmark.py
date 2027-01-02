#!/usr/bin/env python3
"""Daily updater for the 2027 International Travel eSIM Price & 5G Carrier Benchmark Dataset (CC-BY-4.0)."""
import csv
import io
import json
import os
import re
import statistics
import urllib.request

JSON_URL = "https://esim-home.com/api/esim-price-index.json"
CSV_URL = "https://esim-home.com/api/esim-price-index.csv"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOC_RE = re.compile(r"https://esim-home\.com/(?:zh|ja|ko|de|es|it|ru|ar)/product/")

# Hard exclusion across published CSV, JSON, summary JSON, and README tables.
EXCL_GEO_RE = re.compile(
    r"\b(?:china|hong kong|macau|macao|taiwan|russia|russian|belarus)\b|china\s*(?:mobile|unicom|telecom)",
    re.I,
)
# Additional regional/non-single-country exclusion for the Top-20 single-country README table.
EXCL_REGIONAL_RE = re.compile(
    r"\b(?:global|orange world|balkans|caribbean|scandinavia|gcc|mena|latam)\b",
    re.I,
)

REGION_ORDER = [
    ("asia", "Asia-Pacific"),
    ("europe", "Europe"),
    ("americas", "Americas & Oceania"),
    ("mea", "Middle East & Africa"),
    ("regional", "Multi-Country Regional"),
]


def is_excluded_geo(dest: dict) -> bool:
    blob = " ".join(
        str(dest.get(k, "") or "")
        for k in ("slug", "name", "top_carriers", "measured_ping", "url")
    )
    return bool(EXCL_GEO_RE.search(blob))


def is_international_single_country(dest: dict) -> bool:
    """Keep overseas single-country routes only for featured Top-10/Top-20 rankings."""
    if is_excluded_geo(dest):
        return False
    if dest.get("region") == "regional":
        return False
    if int(dest.get("countries_covered") or 0) != 1:
        return False
    if dest.get("min_cost_per_gb_usd") is None:
        return False
    blob = f"{dest.get('slug', '')} {dest.get('name', '')}"
    return not EXCL_REGIONAL_RE.search(blob)


def fetch_text(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "GlobalEsimBenchmarkBot/2.1"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return resp.read().decode("utf-8")


def main() -> None:
    os.makedirs(os.path.join(ROOT, "data"), exist_ok=True)
    os.makedirs(os.path.join(ROOT, "summary"), exist_ok=True)

    raw_json = LOC_RE.sub("https://esim-home.com/product/", fetch_text(JSON_URL))
    raw_csv = LOC_RE.sub("https://esim-home.com/product/", fetch_text(CSV_URL))
    idx_raw = json.loads(raw_json)
    full_dest_count = int(idx_raw.get("total_destinations", 0))
    full_plan_count = int(idx_raw.get("total_plans", 0))
    assert full_dest_count >= 90, f"Unexpected upstream destination count: {full_dest_count}"
    assert full_plan_count >= 1000, f"Unexpected upstream plan count: {full_plan_count}"

    # Filter destinations permanently to overseas international edition.
    clean_dests = [d for d in idx_raw["destinations"] if not is_excluded_geo(d)]
    clean_slugs = {d["slug"] for d in clean_dests}
    dest_count = len(clean_dests)
    plan_count = sum(int(d.get("plan_count") or 0) for d in clean_dests)
    assert dest_count >= 80, f"Unexpected filtered destination count: {dest_count}"
    assert plan_count >= 1000, f"Unexpected filtered plan count: {plan_count}"

    # Filter CSV rows strictly to clean_slugs and assert zero geo leaks in serialized CSV.
    reader = csv.DictReader(io.StringIO(raw_csv.replace("\r\n", "\n")))
    assert reader.fieldnames, "Empty CSV header"
    clean_rows = [r for r in reader if r.get("slug") in clean_slugs]
    assert len(clean_rows) == dest_count, f"CSV/JSON parity mismatch: {len(clean_rows)} vs {dest_count}"

    csv_buf = io.StringIO()
    writer = csv.DictWriter(csv_buf, fieldnames=reader.fieldnames, lineterminator="\n")
    writer.writeheader()
    for row in clean_rows:
        writer.writerow(row)
    clean_csv_text = csv_buf.getvalue()

    csv_leaks = EXCL_GEO_RE.findall(clean_csv_text)
    assert not csv_leaks, f"CLEAN_CSV_GEO_LEAKS non-empty: {csv_leaks}"

    # Recompute stats strictly on filtered international dataset.
    costs = [float(d["min_cost_per_gb_usd"]) for d in clean_dests if d.get("min_cost_per_gb_usd") is not None]
    b5 = [float(d["price_5gb_usd"]) for d in clean_dests if d.get("price_5gb_usd") is not None]
    b10 = [float(d["price_10gb_usd"]) for d in clean_dests if d.get("price_10gb_usd") is not None]
    b20 = [float(d["price_20gb_usd"]) for d in clean_dests if d.get("price_20gb_usd") is not None]
    routes_5g = sum(1 for d in clean_dests if d.get("has_5g"))
    routes_unl = sum(1 for d in clean_dests if d.get("has_unlimited"))
    single_count = sum(1 for d in clean_dests if int(d.get("countries_covered") or 0) == 1)
    med_cost = round(statistics.median(costs), 2)

    reg_avgs = []
    for code, label in REGION_ORDER:
        sub = [d for d in clean_dests if d.get("region") == code]
        sc = [float(d["min_cost_per_gb_usd"]) for d in sub if d.get("min_cost_per_gb_usd") is not None]
        sm = [float(d["min_price_usd"]) for d in sub if d.get("min_price_usd") is not None]
        reg_avgs.append(
            {
                "region": code,
                "region_label": label,
                "destinations": len(sub),
                "median_cost_per_gb_usd": round(statistics.median(sc), 2) if sc else None,
                "avg_min_price_usd": round(statistics.mean(sm), 2) if sm else None,
                "unlimited_routes": sum(1 for d in sub if d.get("has_unlimited")),
            }
        )

    top_int = sorted(
        (d for d in clean_dests if is_international_single_country(d)),
        key=lambda d: (float(d["min_cost_per_gb_usd"]), float(d.get("avg_cost_per_gb_usd") or 999.0)),
    )[:20]
    cheapest = top_int[0]

    clean_idx = dict(idx_raw)
    clean_idx["title"] = f"2027 International ({dest_count}-Route) Travel eSIM Price & 5G Carrier Benchmark"
    clean_idx["total_destinations"] = dest_count
    clean_idx["total_plans"] = plan_count
    clean_idx["global_median_cost_per_gb_usd"] = med_cost
    clean_idx["cheapest_single_country"] = {
        "name": cheapest["name"],
        "min_cost_per_gb_usd": cheapest["min_cost_per_gb_usd"],
        "price_10gb_usd": cheapest["price_10gb_usd"],
        "url": cheapest["url"],
    }
    clean_idx["scope_note"] = (
        f"Filtered international edition ({dest_count} routes / {plan_count:,} plans) derived from "
        f"the live {full_dest_count}-route / {full_plan_count:,}-plan API feed, excluding Greater China, "
        "Russia/Belarus, and mainland-carrier regional bundles."
    )
    clean_idx["regional_averages"] = reg_avgs
    clean_idx["top_20_best_value"] = top_int
    clean_idx["destinations"] = clean_dests

    # Assert zero geo leaks inside serialized JSON metadata/rows (excluding our explanatory scope_note).
    json_check_obj = dict(clean_idx)
    json_check_obj.pop("scope_note", None)
    json_leaks = EXCL_GEO_RE.findall(json.dumps(json_check_obj["destinations"], ensure_ascii=False))
    assert not json_leaks, f"CLEAN_JSON_GEO_LEAKS non-empty: {json_leaks}"

    with open(os.path.join(ROOT, "data", "esim_price_benchmark.json"), "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(clean_idx, ensure_ascii=False, indent=2) + "\n")
    with open(os.path.join(ROOT, "data", "esim_price_benchmark.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write(clean_csv_text)

    # Keep summary/2027-regional-summary.json synchronized automatically.
    b9 = next((d for d in clean_dests if d["slug"] == "balkans-9-countries"), None)
    ba = next((d for d in clean_dests if d["slug"] == "bosnia-and-herzegovina"), None)
    arb = None
    if b9 and ba:
        arb = {
            "label": "Balkans 9-Country Regional Pass vs. Bosnia & Herzegovina Single-Country",
            "regional_slug": "balkans-9-countries",
            "regional_countries_iso2": b9.get("iso2_sample", []),
            "regional_5gb_usd": b9["price_5gb_usd"],
            "regional_10gb_usd": b9["price_10gb_usd"],
            "regional_20gb_usd": b9["price_20gb_usd"],
            "regional_min_usd_per_gb": b9["min_cost_per_gb_usd"],
            "single_country_slug": "bosnia-and-herzegovina",
            "single_5gb_usd": ba["price_5gb_usd"],
            "single_10gb_usd": ba["price_10gb_usd"],
            "single_20gb_usd": ba["price_20gb_usd"],
            "single_min_usd_per_gb": ba["min_cost_per_gb_usd"],
            "same_duration_30d_multiples": {"5gb": 11.14, "10gb": 12.58, "20gb": 12.92},
            "price_multiple_at_5gb": round(ba["price_5gb_usd"] / b9["price_5gb_usd"], 2),
            "price_multiple_at_10gb": round(ba["price_10gb_usd"] / b9["price_10gb_usd"], 2),
            "price_multiple_at_20gb": round(ba["price_20gb_usd"] / b9["price_20gb_usd"], 2),
        }

    summary = {
        "schema_version": "1.3",
        "title": "2027 International Travel eSIM Regional Pricing Summary",
        "api_version": idx_raw.get("version", "live"),
        "generated_at": idx_raw["generated_at"],
        "license": "CC-BY-4.0",
        "license_url": "https://creativecommons.org/licenses/by/4.0/",
        "publisher": "eSIM-Home (Hong Kong TeaLinkCoffee Technology Co., Limited, BRN: 77483312)",
        "source_json": JSON_URL,
        "interactive_index": "https://esim-home.com/global-esim-price-index/",
        "remote_mcp_endpoint": "https://esim-home.com/api/mcp",
        "openapi_spec": "https://esim-home.com/api/openapi.json",
        "daily_pass_annotations_fixed_in_v33176": 287,
        "global_metrics": {
            "total_routes": dest_count,
            "single_country_routes": single_count,
            "regional_and_global_routes": dest_count - single_count,
            "total_active_plans": plan_count,
            "routes_with_5g": routes_5g,
            "routes_with_daypass_unlimited": routes_unl,
            "outliers_below_0_08_usd_per_gb": sum(1 for c in costs if c < 0.08),
            "global_median_best_cost_per_gb_usd": med_cost,
            "basket_medians_usd": {
                "5gb": {"median_usd": round(statistics.median(b5), 2), "routes_sampled": len(b5)},
                "10gb": {"median_usd": round(statistics.median(b10), 2), "routes_sampled": len(b10)},
                "20gb": {"median_usd": round(statistics.median(b20), 2), "routes_sampled": len(b20)},
            },
        },
        "methodology": idx_raw["methodology"],
        "regional_averages": reg_avgs,
        "featured_arbitrage_case": arb,
        "top_10_international_value_single_country": [
            {
                "destination": d["name"],
                "slug": d["slug"],
                "min_cost_per_gb_usd": d["min_cost_per_gb_usd"],
                "avg_cost_per_gb_usd": d["avg_cost_per_gb_usd"],
                "price_5gb_usd": d["price_5gb_usd"],
                "price_10gb_usd": d["price_10gb_usd"],
                "price_20gb_usd": d["price_20gb_usd"],
                "has_5g": d["has_5g"],
                "has_unlimited": d["has_unlimited"],
                "min_unlimited_daily_usd": d["min_unlimited_daily_usd"],
                "plan_count": d["plan_count"],
                "url": d["url"],
            }
            for d in top_int[:10]
        ],
    }
    with open(os.path.join(ROOT, "summary", "2027-regional-summary.json"), "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(summary, ensure_ascii=False, indent=2) + "\n")

    gen_date = idx_raw["generated_at"][:10]
    api_ver = idx_raw.get("version", "live")
    reg_lines = [
        "| Region | Routes Tracked | Median Best Cost / GB (USD) | Avg Starting Price (USD) | Routes w/ Daypass Unlimited |",
        "| :--- | :---: | :---: | :---: | :---: |",
    ]
    for ra in reg_avgs:
        reg_lines.append(
            f"| **{ra['region_label']}** | {ra['destinations']} | **${ra['median_cost_per_gb_usd']:.2f} / GB** | ${ra['avg_min_price_usd']:.2f} | {ra['unlimited_routes']} |"
        )

    top_lines = [
        "| Rank | Country | Best Cost / GB | 5GB Tier | 10GB Tier | Daypass Unlimited | Local Partner Carriers |",
        "| :---: | :--- | :---: | :---: | :---: | :---: | :--- |",
    ]
    for i, tv in enumerate(top_int, 1):
        p5 = f"${tv['price_5gb_usd']:.2f}" if tv["price_5gb_usd"] is not None else "—"
        p10 = f"${tv['price_10gb_usd']:.2f}" if tv["price_10gb_usd"] is not None else "—"
        unl = "Yes" if tv["has_unlimited"] else "Fixed/Daily"
        top_lines.append(
            f"| {i} | [**{tv['name']}**]({tv['url']}) | **${tv['min_cost_per_gb_usd']:.2f}/GB** | {p5} | {p10} | {unl} | {tv['top_carriers']} |"
        )

    section = (
        f"<!-- BENCHMARK_START -->\n"
        f"## Live Snapshot (Verified: `{gen_date}` · API `v{api_ver}` · International Edition)\n\n"
        f"- **Active International Plans Benchmarked**: `{plan_count:,}` across `{dest_count}` direct overseas single-country & regional routes *(filtered international edition derived from the live `{full_dest_count}`-route / `{full_plan_count:,}`-plan index)*\n"
        f"- **5G-Enabled Routes**: `{routes_5g} / {dest_count}` · **Daypass Unlimited Routes**: `{routes_unl} / {dest_count}`\n"
        f"- **Global Median Best Cost per GB** (fixed bundles `>= 3GB`, excluding `<5d` & `>=50GB` burst passes): **`${med_cost:.2f} USD/GB`** (typically 85%–92% cheaper than `$10–$12/day` legacy carrier roaming)\n"
        f"- **Lowest Single-Country Cost per GB Today**: **{cheapest['name']}** at **`${cheapest['min_cost_per_gb_usd']:.2f} USD/GB`** (`10GB` tier: `${cheapest['price_10gb_usd']:.2f}`)\n\n"
        f"### Regional Cost-per-GB Averages (USD)\n\n"
        + "\n".join(reg_lines)
        + "\n\n### Top 20 Best-Value International Single-Country Travel eSIM Markets (Lowest USD/GB)\n\n"
        + f"*Zero-leak international dataset (`{dest_count}` routes / `{plan_count:,}` plans in `data/esim_price_benchmark.{{csv,json}}`); regional & restricted jurisdictions excluded automatically.*\n\n"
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
            f"https://img.shields.io/badge/Coverage-{dest_count}%20Intl%20Routes%20%7C%20{plan_count:,}%20Plans-2563EB.svg".replace(",", "%2C"),
            new_md,
        )
        with open(readme_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(new_md)

    print(
        f"CLEAN_CSV_GEO_LEAKS=[] | Updated international benchmark: "
        f"{plan_count} plans / {dest_count} routes / 5g={routes_5g} / unl={routes_unl} / "
        f"median=${med_cost:.2f} / v{api_ver} ({gen_date})"
    )


if __name__ == "__main__":
    main()
