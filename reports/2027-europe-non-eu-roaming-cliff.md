# Europe's Non-EU Roaming Cliff (2027 Open Dataset Analysis)

**Published:** `2027-01-02` · **API Baseline:** `v3.3.175` (`7,912` active retail prepaid plans across `103` direct routes)  
**License:** `CC-BY-4.0` · **Source Data:** [`data/esim_price_benchmark.json`](../data/esim_price_benchmark.json) · [`CSV`](../data/esim_price_benchmark.csv) · [`Interactive Index`](https://esim-home.com/global-esim-price-index/)

> **Methodology Note:** EU/EEA "Roam Like at Home" protections do **not** cover non-EU Balkan states, Switzerland, the United Kingdom, or Turkey (carrier policies vary). All USD prices below reflect live retail prepaid eSIM tariffs with zero activation fees, unrestricted Personal Hotspot, and a 14-day refund guarantee for unused, uninstalled profiles. To prevent apples-to-oranges distortion, we explicitly separate **same-duration `30d-vs-30d` retail list comparisons** from **cross-validity `min-vs-min` floor snapshots**.

---

## 1. Headline Finding: Bosnia & Herzegovina Single-Country vs. Balkans 9-Country Pass

The `Balkans (9 Countries)` regional bundle covers **`AL, BA, BG, GR, HR, ME, MK, RS, SI`** (confirmed `BA` = Bosnia & Herzegovina included). Buying a standalone Bosnia & Herzegovina pass instead of the 9-country regional pass produces the steepest single-country penalty in our entire 103-route benchmark:

### A. Strict Same-Duration Retail List Comparison (`30d-vs-30d`, Verified Audit)
Comparing strictly **30-day** validity tiers side by side (eliminating validity-window differences):

| Basket Tier | Balkans (9 Countries) `30d` vs. Bosnia `30d` Ratio | Interpretation |
| :--- | :---: | :--- |
| **5GB (`30d-vs-30d`)** | **`11.14×`** | Standalone Bosnia 30-day fixed tier costs over **11×** the regional pass |
| **10GB (`30d-vs-30d`)** | **`12.58×`** | Standalone Bosnia 30-day fixed tier costs **12.58×** the regional pass |
| **20GB (`30d-vs-30d`)** | **`12.92×`** | Standalone Bosnia 30-day fixed tier costs nearly **13×** the regional pass |

*(Note: Exact 30-day SKU ratios come from the verified `v3.3.175` cross-validity retail list audit; the aggregate route JSON below reports lowest available price per basket regardless of validity window.)*

### B. Aggregate Route Floor Snapshot (`min-vs-min`, from `data/esim_price_benchmark.json`)

| Basket Tier | Balkans (9 Countries) Floor | Bosnia & Herzegovina Floor | Floor Ratio (`min-vs-min`) |
| :--- | :---: | :---: | :---: |
| **5GB** | `$4.45` | `$67.84` | **`15.24×`** |
| **10GB** | `$7.36` | `$118.71` | **`16.13×`** |
| **20GB** | `$13.59` | `$220.46` | **`16.22×`** |
| **Filtered best `USD/GB`**\* | `$0.58/GB` | `$10.17/GB` | **`17.53×`** |

*\*Filtered `min_cost_per_gb_usd` reflects fixed-GB bundles `>= 3GB`, excluding short-validity (`< 5 days`) mega-cap (`>= 50GB`) burst passes.*

---

## 2. Full Balkans & Southeastern Europe Matrix (`v3.3.175`, USD)

| Route | Countries | Plans | 5GB Floor | 10GB Floor | 20GB Floor | Best $/GB | Avg $/GB | 5G | Daypass Unlimited | Carriers & Measured Ping |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Balkans (9 Countries)** | 9 | 222 | **$4.45** | **$7.36** | **$13.59** | **$0.58** | $0.87 | Yes | Yes (`$3.54/d`) | ONE, Vodafone, A1 Bulgaria, Vivacom · `25 ms` |
| Bulgaria | 1 | 18 | $7.66 | $11.67 | $22.16 | $0.88 | $1.51 | Yes | No | Vivacom, Yettel · `25 ms` |
| Croatia | 1 | 18 | $7.64 | $11.64 | $22.12 | $0.88 | $1.51 | Yes | No | Tele2, Hrvatski · `24 ms` |
| Romania *(outside B9)* | 1 | 9 | $7.79 | $11.88 | $22.59 | $0.89 | $1.24 | Yes | No | Orange, Vodafone, Digi · `19 ms` |
| Greece | 1 | 9 | $7.87 | $11.99 | $22.81 | $0.90 | $1.25 | Yes | No | COSMOTE, Vodafone, Nova · `21 ms` |
| Slovenia | 1 | 9 | $9.15 | $13.99 | $26.71 | $1.06 | $1.46 | Yes | No | Telekom Slovenije, A1, Telemach · `18 ms` |
| Albania | 1 | 9 | $9.32 | $14.28 | $27.26 | $1.08 | $1.48 | No | No | Vodafone (4G) · `28 ms` |
| Montenegro | 1 | 9 | $13.93 | $21.44 | $41.13 | $1.64 | $2.24 | Yes | No | Crnogorski Telekom, One · `22 ms` |
| Serbia | 1 | 9 | $14.52 | $22.31 | $42.85 | $1.70 | $2.33 | No | No | Yettel, mts (4G) · `21 ms` |
| Bosnia & Herzegovina | 1 | 9 | $67.84 | $118.71 | $220.46 | $10.17 | $11.87 | No | No | HT Eronet, BH Telecom, Mtel (4G) · `30 ms` |

**Key Structural Observation:** Every single standalone route inside the 9-country bundle costs more than the regional bundle (`~1.6×` higher even in EU markets like Croatia and Bulgaria; `~2.9–3.0×` higher in Montenegro and Serbia; `11.14×–12.92×` same-duration `30d` / `15.24×–16.22×` floor in Bosnia & Herzegovina).

---

## 3. Western & Non-EU European Hubs: Single-Country vs. Pan-European Passes

Not every non-EU European market shows a Balkan-style cliff. High-volume inbound hubs like Turkey, the UK, and Switzerland behave very differently:

| Route | Countries | Plans | 5GB Floor | 10GB Floor | 20GB Floor | Best $/GB | 5G | Daypass Unlimited | Carriers & Measured Ping |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Turkey** | 1 | 379 | **$3.05** | **$4.79** | **$7.12** | **$0.36** | Yes | Yes (`$2.04/d`) | Turk Telekom, Vodafone · `22 ms` |
| United Kingdom | 1 | 9 | $7.00 | $10.45 | $19.48 | $0.97 | Yes | No | EE, Vodafone, O2 · `16 ms` |
| Switzerland | 1 | 9 | $8.68 | $13.25 | $25.26 | $1.00 | Yes | No | Swisscom, Sunrise, Salt · `15 ms` |
| Norway | 1 | 9 | $9.19 | $14.05 | $26.79 | $1.06 | Yes | No | Telenor, Telia · `18 ms` |
| Iceland | 1 | 9 | $9.91 | $15.27 | $29.12 | $1.16 | Yes | No | Siminn, Nova, Vodafone · `24 ms` |
| **Europe Local-Route (33)** | 33 | 92 | **$3.27** | **$4.82** | **$8.32** | **$0.42** | Yes | Yes (`$2.57/d`) | Orange, SFR, Bouygues, Telekom · `18 ms` |
| Europe 33 Countries | 33 | 92 | $4.86 | $7.71 | $15.96 | $0.75 | Yes | Yes (`$3.19/d`) | Orange, SFR, Bouygues, Telekom · `21 ms` |
| Europe 41 Countries | 41 | 92 | $4.05 | $6.35 | $11.41 | $0.57 | Yes | Yes (`$3.57/d`) | Vodafone, One, A1, Magenta · `22 ms` |
| **Europe (42 Countries)** | 42 | 222 | **$4.05** | **$6.35** | **$11.41** | **$0.57** | Yes | Yes (`$3.50/d`) | A1, 3, T-Mobile, Telenet · `22 ms` |
| Europe Orange Holiday (Voice) | 42 | 5 | — | — | $15.76 | $0.33 | Yes | No | Orange · `19 ms` |

### Practical Buying & Routing Rules for Developers and Travelers
1. **Supply depth predicts pricing power:** Turkey carries `379` active SKUs and posts `$0.36/GB` (`$7.12` for 20GB); thin standalone markets with only `9` SKUs (Bosnia, Serbia, Montenegro, Iceland) sit drastically higher.
2. **Always cross-check regional coverage lists against single-country queries:** Travel APIs and AI agents that filter strictly by `countries_covered == 1` overquote travelers in non-EU Europe by `1.5×` to `12.9×` (same-duration `30d`).
3. **Verify exact included countries before checkout:** Romania (`RO`) is excluded from `Balkans (9 Countries)`, while UK/Switzerland coverage varies across `Europe 33 / 41 / 42` passes.

---

## Citation (`CC-BY-4.0`)

```bibtex
@misc{esim_home_europe_roaming_cliff_2027,
  author       = {eSIM-Home Research Team},
  title        = {Europe's Non-EU Roaming Cliff (2027 Open Dataset Analysis)},
  year         = {2027},
  publisher    = {Hong Kong TeaLinkCoffee Technology Co., Limited},
  url          = {https://github.com/YANW-RGB/global-esim-price-benchmark/blob/main/reports/2027-europe-non-eu-roaming-cliff.md},
  note         = {Live API v3.3.175 (7,912 plans across 103 routes), CC-BY-4.0}
}
```
