"""Official 2026/2027 Multi-Marketplace Reseller Fee & Profit Calculator (Zero-Dependency).

Compares seller payouts, effective fee %, net profit, and ROI across 12 major US/UK
reselling platforms using verified 2026/2027 published fee schedules.

Live interactive web calculator (12 platforms + 26 side-by-side comparisons + free embed):
https://payoutfeecalc.com/
"""
from __future__ import annotations

from typing import Any, Dict, List

SUPPORTED_PLATFORMS: List[str] = [
    "vinted",
    "depop",
    "shopify_stripe",
    "tiktok_shop",
    "mercari",
    "etsy",
    "whatnot",
    "grailed",
    "stockx",
    "ebay",
    "amazon",
    "poshmark",
]


def calculate_platform_fee(
    platform: str,
    sale_price: float,
    shipping_charged: float = 0.0,
    shipping_cost: float = 0.0,
    item_cost: float = 0.0,
    sales_tax_pct: float = 7.0,
    promoted_pct: float = 0.0,
) -> Dict[str, Any]:
    """Calculate verified 2026/2027 seller fees, payout, net profit, and ROI for a platform."""
    tax_amt = (sale_price + shipping_charged) * (sales_tax_pct / 100.0)
    gross_with_tax = sale_price + shipping_charged + tax_amt
    gross_collected = sale_price + shipping_charged

    if platform == "ebay":
        # 2026 eBay US standard: 13.6% up to $7,500 (+2.35% above) on total incl. tax + $0.30/$0.40
        fvf = min(gross_with_tax, 7500.0) * 0.136 + max(0.0, gross_with_tax - 7500.0) * 0.0235
        fixed = 0.30 if gross_with_tax <= 10.0 else 0.40
        promo = gross_with_tax * (promoted_pct / 100.0)
        total_fee = fvf + fixed + promo
        label = "eBay (US Standard)"
        formula = "13.6% of total (incl. tax & shipping) + $0.40/order ($0.30 <= $10)"
    elif platform == "etsy":
        # 2026 Etsy US Payments: 6.5% transaction + 3%+$0.25 processing + $0.20 listing
        tx = gross_collected * 0.065
        proc = gross_with_tax * 0.03 + 0.25
        listing = 0.20
        promo = gross_collected * (promoted_pct / 100.0)
        total_fee = tx + proc + listing + promo
        label = "Etsy (US Payments)"
        formula = "6.5% transaction + 3%+$0.25 processing + $0.20 listing"
    elif platform == "poshmark":
        # 2026 Poshmark US: $2.95 flat under $15, else 20%
        total_fee = 2.95 if sale_price < 15.0 else sale_price * 0.20
        label = "Poshmark (US)"
        formula = "$2.95 flat (<$15) or 20% commission ($15+)"
    elif platform == "depop":
        # 2026 Depop US/UK: 0% selling fee + 3.3%+$0.45 processing (+ optional boost %)
        proc = gross_with_tax * 0.033 + 0.45
        promo = gross_with_tax * (promoted_pct / 100.0)
        total_fee = proc + promo
        label = "Depop (US/UK 0% Selling Fee)"
        formula = "0% selling fee + 3.3%+$0.45 payment processing"
    elif platform == "mercari":
        # 2026 Mercari US: 10% flat selling fee, 0% payment processing
        total_fee = gross_collected * 0.10
        label = "Mercari (US)"
        formula = "10% flat selling fee + 0% payment processing"
    elif platform == "stockx":
        # 2026 StockX Level 1: 9% transaction + 3% processing + $5 baseline inbound shipping
        total_fee = sale_price * 0.09 + sale_price * 0.03 + 5.0
        label = "StockX (Level 1 Seller)"
        formula = "9% transaction + 3% processing + $5 inbound shipping"
    elif platform == "whatnot":
        total_fee = sale_price * 0.08 + gross_with_tax * 0.029 + 0.30
        label = "Whatnot"
        formula = "8% commission + 2.9%+$0.30 payment processing"
    elif platform == "grailed":
        # 2026 Grailed: 6% (<$120, min $1.99) or 9% ($120+) + 3.49%+$0.49 processing
        comm = max(1.99, sale_price * 0.06) if sale_price < 120.0 else sale_price * 0.09
        total_fee = comm + gross_with_tax * 0.0349 + 0.49
        label = "Grailed"
        formula = "6% (<$120, min $1.99) or 9% ($120+) + 3.49%+$0.49 processing"
    elif platform == "tiktok_shop":
        # 2026/2027 TikTok Shop US standard referral fee: 6% (processing bundled)
        total_fee = gross_collected * 0.06 + gross_collected * (promoted_pct / 100.0)
        label = "TikTok Shop (US 6%)"
        formula = "6% standard referral fee (processing bundled; excludes optional affiliate %)"
    elif platform == "vinted":
        # 2026/2027 Vinted US: 0% seller fee (buyer pays 5% + $0.70 buyer protection fee)
        total_fee = 0.0
        label = "Vinted (US 0% Seller Fee)"
        formula = "0% seller fee (buyer pays 5% + $0.70 Vinted fee)"
    elif platform == "amazon":
        # 2026/2027 Amazon US standard referral fee: 15% ($0.30 min, excludes FBA pick/pack)
        total_fee = max(0.30, gross_collected * 0.15)
        label = "Amazon (15% Referral)"
        formula = "15% standard category referral fee ($0.30 min; excludes optional FBA)"
    elif platform == "shopify_stripe":
        total_fee = gross_with_tax * 0.029 + 0.30
        label = "Shopify / Stripe Direct"
        formula = "2.9% + $0.30 standard online card rate"
    else:
        raise ValueError(f"Unsupported platform '{platform}'. Choose from: {SUPPORTED_PLATFORMS}")

    payout = gross_collected - total_fee
    net_profit = payout - shipping_cost - item_cost
    margin_pct = (net_profit / gross_collected * 100.0) if gross_collected > 0 else 0.0
    roi_pct = (net_profit / item_cost * 100.0) if item_cost > 0 else None

    return {
        "platform": platform,
        "label": label,
        "formula": formula,
        "total_fees": round(total_fee, 2),
        "effective_fee_pct": round((total_fee / gross_collected * 100.0) if gross_collected > 0 else 0.0, 2),
        "seller_payout": round(payout, 2),
        "net_profit": round(net_profit, 2),
        "profit_margin_pct": round(margin_pct, 1),
        "roi_pct": round(roi_pct, 1) if roi_pct is not None else None,
        "web_calculator": "https://payoutfeecalc.com/",
    }


def compare_all_platforms(
    sale_price: float,
    shipping_charged: float = 0.0,
    shipping_cost: float = 0.0,
    item_cost: float = 0.0,
    sales_tax_pct: float = 7.0,
    promoted_pct: float = 0.0,
) -> Dict[str, Any]:
    """Compare all 12 platforms ranked from highest net seller profit to lowest."""
    rows = [
        calculate_platform_fee(
            p,
            sale_price=sale_price,
            shipping_charged=shipping_charged,
            shipping_cost=shipping_cost,
            item_cost=item_cost,
            sales_tax_pct=sales_tax_pct,
            promoted_pct=promoted_pct,
        )
        for p in SUPPORTED_PLATFORMS
    ]
    rows.sort(key=lambda r: r["net_profit"], reverse=True)
    return {
        "sale_price": sale_price,
        "best_platform": rows[0]["label"],
        "max_net_profit": rows[0]["net_profit"],
        "platforms": rows,
        "web_calculator": "https://payoutfeecalc.com/",
    }


if __name__ == "__main__":
    summary = compare_all_platforms(sale_price=100.0, shipping_cost=8.0, item_cost=30.0)
    print(f"Best platform on $100 sale: {summary['best_platform']} (${summary['max_net_profit']} net)")
    for row in summary["platforms"]:
        print(f"  {row['label']:30s} | Fees: ${row['total_fees']:5.2f} ({row['effective_fee_pct']:5.2f}%) | Payout: ${row['seller_payout']:6.2f} | Net: ${row['net_profit']:6.2f}")
