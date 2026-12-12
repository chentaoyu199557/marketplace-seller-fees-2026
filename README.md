# marketplace-seller-fees-2026

Zero-dependency Python fee and net-profit calculator comparing **12 major US/UK reselling marketplaces** using verified **2026/2027 official seller fee schedules**.

- **Live interactive multi-marketplace comparator (12 platforms + 120 price-point guides):** [https://payoutfeecalc.com/](https://payoutfeecalc.com/)
- **Head-to-Head Comparisons (eBay vs Depop, Poshmark vs Mercari, TikTok Shop vs Amazon):** [https://payoutfeecalc.com/](https://payoutfeecalc.com/)
- **Free Embeddable Calculator Widget for Reseller Blogs & Tools:** [https://payoutfeecalc.com/embed](https://payoutfeecalc.com/embed)

## Quick Start

```python
from marketplace_fees_2026 import calculate_platform_fee, compare_all_platforms

# Single platform
ebay = calculate_platform_fee("ebay", sale_price=100.0, shipping_cost=8.0, item_cost=30.0)
print(ebay["total_fees"], ebay["net_profit"])

# Rank all 12 platforms side by side
report = compare_all_platforms(sale_price=100.0, shipping_cost=8.0, item_cost=30.0)
print(report["best_platform"], report["max_net_profit"])
```

## Verified 2026/2027 Fee Schedule Summary (Standard Categories)

| Platform | Verified 2026/2027 Seller Fee Formula |
|---|---|
| **Vinted (US)** | 0% seller fee (buyer pays 5% + $0.70 protection fee) |
| **Depop (US/UK)** | 0% selling fee + 3.3% + $0.45 payment processing |
| **Shopify / Stripe Direct** | 2.9% + $0.30 online card rate |
| **TikTok Shop (US)** | 6% standard referral fee (processing bundled) |
| **Mercari (US)** | 10% flat selling fee + 0% payment processing |
| **Etsy (US Payments)** | 6.5% transaction + 3% + $0.25 processing + $0.20 listing |
| **Whatnot** | 8% commission + 2.9% + $0.30 processing |
| **Grailed** | 6% (<$120, min $1.99) or 9% ($120+) + 3.49% + $0.49 processing |
| **StockX (Level 1)** | 9% transaction + 3% processing + $5 baseline shipping |
| **eBay (US Standard)** | 13.6% of total incl. sales tax & shipping (up to $7,500) + $0.40 ($0.30 <= $10) |
| **Amazon (US Standard)** | 15% referral fee ($0.30 min; excludes optional FBA pick/pack) |
| **Poshmark (US)** | $2.95 flat (<$15) or 20% commission ($15+) |

## License
MIT — maintained by [PayoutFeeCalc.com](https://payoutfeecalc.com/).
