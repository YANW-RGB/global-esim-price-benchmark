# Uncapped vs. Speed-Capped & Daily-FUP Travel eSIMs (2027 Audit)

**Published:** `2027-01-02` · **API Baseline:** `v3.3.176` (`7,919` active retail prepaid plans across `103` direct routes)  
**License:** `CC-BY-4.0` · **Source Data:** [`data/esim_price_benchmark.json`](../data/esim_price_benchmark.json) · [`CSV`](../data/esim_price_benchmark.csv) · [`Interactive Index`](https://esim-home.com/global-esim-price-index/)

> **Scope Note:** Across all **`103`** live routes in `v3.3.176`, exactly **`38`** routes expose a dedicated `Daypass Unlimited` tier (and `65` routes offer only fixed-GB or daily-capped plans). To maintain a strictly international dataset view, **36 international routes** are tabulated in Section 3 below (two Greater China routes in the full JSON feed are omitted from the featured table; totals remain exact to the live API).

---

## 1. How to Tell the Four "Unlimited" Architectures Apart

Retail travel eSIMs marketed as "unlimited" typically fall into one of four technically distinct profiles. Comparing headline daily prices without classifying the throttle rule is misleading:

| Tier Archetype | Speed Before Cap | Trigger | Post-Trigger Speed | Video Calls / Laptop Hotspot Impact |
| :--- | :--- | :--- | :--- | :--- |
| **1. Fixed Total Data Pool** *(e.g. 5GB / 10GB / 20GB)* | Full 5G/4G | Pool exhausted | Hard stop (or top-up) | Predictable full speed; best `USD/GB` for light/moderate trips |
| **2. Daily-FUP Pass** *(e.g. `1GB/day` or `5GB/day`)* | Full 5G/4G | Daily 24h cap crossed | Throttled (commonly **`384 kbps`**) until next 24h reset | Navigation & messaging survive; Zoom screen share, SSH sync, and cloud backups stall |
| **3. Fixed-Bandwidth Capped Unlimited** *(e.g. `5 Mbps` or `10 Mbps` cap)* | Capped from byte 1 | Always active | Constant **`5–10 Mbps`** ceiling | Fine for HD streaming/remote calls; slower for large OS updates or heavy uploads |
| **4. True Uncapped `Daypass Unlimited`** | Full local partner 5G/4G | None (no usage-based step-down) | No automated usage throttle | Viable for multi-device laptop hotspot, corporate VPN (WireGuard/AnyConnect), and full-day calls |

### 3-Step Buyer & Data-Aggregator Audit Method
1. **Check the speed-cap flag separately from `isUnlimited`:** In comparison engines and API feeds, verify fields such as `slowSpeedKbps`, `fupDailyMb`, or `maxSpeedMbps` rather than trusting marketing titles alone.
2. **Verify hotspot / tethering terms explicitly:** Some consumer "unlimited" passes restrict Wi-Fi/USB tethering even when phone browsing is uncapped.
3. **Compare the unlimited daily floor against fixed 10GB:** When a route's unlimited daily rate exceeds `~$5–$7/day` (such as Gulf hubs or multi-country Africa), a 5-day traveler using under `10GB` typically saves **40%–55%** with a fixed `10GB` bundle instead.

---

## 2. Regional Spread of `Daypass Unlimited` Availability (`v3.3.176`)

| Region | Total Routes | Routes w/ `Daypass Unlimited` | Share | Regional Median Best `$/GB` (Fixed `>=3GB`) |
| :--- | :---: | :---: | :---: | :---: |
| **Asia-Pacific** | 19 | 12 | 63% | `$0.49/GB` |
| **Middle East & Africa** | 8 | 6 | 75% | `$1.59/GB` |
| **Americas & Oceania** | 14 | 8 | 57% | `$1.55/GB` |
| **Multi-Country Regional** | 22 | 10 | 45% | `$1.10/GB` |
| **Europe** *(single-country)* | 40 | 2 | 5% | `$0.98/GB` |
| **Global Total** | **103** | **38** | **37%** | **`$1.00/GB`** |

**Structural Takeaway:** Single-country European routes rarely offer standalone `Daypass Unlimited` (`2 / 40`, notably Turkey and Russia), because European buyers overwhelmingly get better supply and lower unlimited floors from **multi-country European passes** (`Europe Local-Route 33` `$2.57/day`, `Europe 33` `$3.19/day`, `Europe 42` `$3.50/day`, `Europe 41` `$3.57/day`).

---

## 3. Complete International `Daypass Unlimited` Daily-Floor Table (`36` International Routes, USD)

Sorted by lowest `min_unlimited_daily_usd` (best daily rate across active durations on the route as of `2027-01-02`, `API v3.3.176`):

| Route | Region | Unlimited Floor / Day | Fixed `10GB` Floor | 5G | Plans | Measured Ping |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| Global Orange World (Voice) | Multi-Country Regional | `$0.97` | — | No | 3 | `30 ms (Global)` |
| South Korea (SKT + 010 Voice) | Asia-Pacific | `$1.26` | — | Yes | 22 | `12 ms (Seoul)` |
| South Korea | Asia-Pacific | `$1.82` | `$6.29` | Yes | 110 | `17 ms (Seoul)` |
| Japan | Asia-Pacific | `$1.87` | `$5.14` | Yes | 282 | `18 ms (Tokyo)` |
| Turkey | Europe | `$2.04` | `$4.79` | Yes | 379 | `22 ms (Istanbul)` |
| Singapore + Malaysia + Thailand | Multi-Country Regional | `$2.41` | `$4.73` | Yes | 310 | `20 ms (SE Asia)` |
| Southeast Asia (5 Countries) | Multi-Country Regional | `$2.46` | `$6.72` | Yes | 192 | `16 ms (SEA)` |
| Singapore | Asia-Pacific | `$2.57` | `$4.40` | Yes | 230 | `15 ms (Singapore)` |
| Europe Local-Route (33) | Multi-Country Regional | `$2.57` | `$4.82` | Yes | 92 | `18 ms (Low-Latency EU)` |
| Taiwan | Asia-Pacific | `$2.60` | `$6.20` | Yes | 159 | `19 ms (Taipei)` |
| Indonesia (Bali) | Asia-Pacific | `$2.61` | `$6.53` | Yes | 192 | `26 ms (Bali/Jakarta)` |
| Australia | Americas & Oceania | `$2.78` | `$6.95` | Yes | 164 | `18 ms (Sydney)` |
| Hong Kong + Macau | Asia-Pacific | `$2.80` | `$4.35` | Yes | 306 | `15 ms (HK-Macau)` |
| United States | Americas & Oceania | `$2.98` | `$5.82` | Yes | 124 | `19 ms (NYC/LA)` |
| Europe 33 Countries | Multi-Country Regional | `$3.19` | `$7.71` | Yes | 92 | `21 ms (Central EU)` |
| Central Asia + Pakistan (4) | Multi-Country Regional | `$3.36` | `$9.18` | Yes | 82 | `34 ms (Almaty/Lahore)` |
| Europe (42 Countries) | Multi-Country Regional | `$3.50` | `$6.35` | Yes | 222 | `22 ms (Pan-EU)` |
| Balkans (9 Countries) | Multi-Country Regional | `$3.54` | `$7.36` | Yes | 222 | `25 ms (Balkans)` |
| Europe 41 Countries | Multi-Country Regional | `$3.57` | `$6.35` | Yes | 92 | `22 ms (All-Europe)` |
| Asia (11 Countries) | Multi-Country Regional | `$3.71` | `$9.39` | Yes | 112 | `18 ms (Multi-Asia)` |
| Philippines | Asia-Pacific | `$3.92` | `$9.00` | Yes | 148 | `28 ms (Manila)` |
| Russian Federation | Europe | `$4.15` | `$11.64` | No | 164 | `28 ms (Moscow)` |
| US & Canada | Americas & Oceania | `$4.30` | `$12.95` | Yes | 168 | `20 ms (Toronto/NYC)` |
| New Zealand | Americas & Oceania | `$4.35` | `$13.91` | Yes | 74 | `19 ms (Auckland)` |
| India | Asia-Pacific | `$5.05` | `$16.16` | Yes | 162 | `27 ms (Delhi/Mumbai)` |
| Egypt | Middle East & Africa | `$5.23` | `$15.60` | No | 82 | `29 ms (Cairo)` |
| Cambodia | Asia-Pacific | `$5.24` | `$17.88` | No | 112 | `32 ms (Phnom Penh)` |
| South Africa | Middle East & Africa | `$5.44` | `$15.34` | Yes | 83 | `24 ms (Cape Town)` |
| Australia + New Zealand | Americas & Oceania | `$5.82` | `$18.52` | Yes | 76 | `19 ms (Trans-Tasman)` |
| United Arab Emirates | Middle East & Africa | `$5.94` | `$15.85` | Yes | 307 | `16 ms (Dubai)` |
| Saudi Arabia | Middle East & Africa | `$6.16` | `$16.52` | Yes | 274 | `19 ms (Riyadh)` |
| MENA 8 Countries | Middle East & Africa | `$7.06` | `$18.02` | Yes | 82 | `26 ms (MENA)` |
| South America 6 (Incl. GF) | Americas & Oceania | `$7.42` | `$18.55` | No | 82 | `35 ms (LATAM)` |
| Brazil | Americas & Oceania | `$7.52` | `$23.88` | Yes | 74 | `25 ms (São Paulo)` |
| USA + Canada + Mexico | Americas & Oceania | `$8.91` | `$19.08` | Yes | 92 | `22 ms (North America)` |
| Africa (17 Countries) | Middle East & Africa | `$19.33` | `$47.98` | No | 74 | `38 ms (Pan-Africa)` |

---

## 4. Notable Break-Even Points (5-Day Trip Example)
- **Japan (`$1.87/day` vs `$5.14` 10GB):** `5 × $1.87 = $9.35` — only `~$4.21` more than fixed 10GB for zero usage-cap worry.
- **United Arab Emirates (`$5.94/day` vs `$15.85` 10GB):** `5 × $5.94 = $29.70` — fixed 10GB saves **`$13.85` (`47%`)** for travelers staying under 10GB.
- **Saudi Arabia (`$6.16/day` vs `$16.52` 10GB):** `5 × $6.16 = $30.80` — fixed 10GB saves **`$14.28` (`46%`)** under 10GB.
- **Africa 17 Countries (`$19.33/day` vs `$47.98` 10GB):** `5 × $19.33 = $96.65` — fixed 10GB cuts cost by **`$48.67` (`50%`)**.

*(Prices reflect live retail floor rates in USD as of `2027-01-02`; verify duration-specific pricing via `https://esim-home.com/api/ai-quote` or `https://esim-home.com/api/mcp`.)*

---

## Citation (`CC-BY-4.0`)

```bibtex
@misc{esim_home_unlimited_fup_audit_2027,
  author       = {eSIM-Home Research Team},
  title        = {Uncapped vs. Speed-Capped and Daily-FUP Travel eSIMs (2027 Audit)},
  year         = {2027},
  publisher    = {Hong Kong TeaLinkCoffee Technology Co., Limited},
  url          = {https://github.com/YANW-RGB/global-esim-price-benchmark/blob/main/reports/2027-unlimited-fup-vs-uncapped-audit.md},
  note         = {Live API v3.3.176 (7,919 plans across 103 routes), CC-BY-4.0}
}
```
