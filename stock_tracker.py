"""
╔══════════════════════════════════════════════════════════╗
║       STOCK PORTFOLIO TRACKER — CodeAlpha Internship     ║
║                        Task 2                            ║
╚══════════════════════════════════════════════════════════╝

Author  : CodeAlpha Intern
Domain  : Python Programming
Concepts: dictionary, input/output, arithmetic, file handling
"""

import csv
import os
from datetime import datetime


# ── Hardcoded Stock Price Dictionary (USD) ──────────────────────────────────────

STOCK_PRICES: dict[str, float] = {
    "AAPL":  180.00,   # Apple Inc.
    "TSLA":  250.00,   # Tesla Inc.
    "GOOGL": 140.00,   # Alphabet Inc.
    "MSFT":  380.00,   # Microsoft Corp.
    "AMZN":  185.00,   # Amazon.com Inc.
    "META":  490.00,   # Meta Platforms
    "NVDA":  875.00,   # NVIDIA Corp.
    "NFLX":  620.00,   # Netflix Inc.
}

OUTPUT_DIR = os.path.dirname(os.path.abspath(__file__))


# ── Display Helpers ─────────────────────────────────────────────────────────────

def print_header() -> None:
    print("\n" + "=" * 58)
    print("     📈  STOCK PORTFOLIO TRACKER  |  CodeAlpha Task 2")
    print("=" * 58)


def print_available_stocks() -> None:
    """Show the hardcoded price list in a neat table."""
    print("\n  Available Stocks (prices in USD):\n")
    print(f"  {'Ticker':<8} {'Company / Symbol':<20} {'Price (USD)':>12}")
    print("  " + "-" * 42)
    labels = {
        "AAPL":  "Apple Inc.",
        "TSLA":  "Tesla Inc.",
        "GOOGL": "Alphabet Inc.",
        "MSFT":  "Microsoft Corp.",
        "AMZN":  "Amazon.com Inc.",
        "META":  "Meta Platforms",
        "NVDA":  "NVIDIA Corp.",
        "NFLX":  "Netflix Inc.",
    }
    for ticker, price in STOCK_PRICES.items():
        print(f"  {ticker:<8} {labels[ticker]:<20} ${price:>10,.2f}")
    print()


# ── Input Helpers ───────────────────────────────────────────────────────────────

def get_stock_input() -> dict[str, int]:
    """Interactively collect stock tickers and quantities from the user."""
    portfolio: dict[str, int] = {}

    print("  Enter your stock holdings. Type 'DONE' when finished.\n")

    while True:
        ticker = input("  Stock ticker (e.g. AAPL): ").strip().upper()

        if ticker == "DONE":
            if not portfolio:
                print("  ⚠  Please add at least one stock first.\n")
                continue
            break

        if ticker not in STOCK_PRICES:
            print(f"  ⚠  '{ticker}' not found. Choose from the list above.\n")
            continue

        qty_str = input(f"  Quantity of {ticker}: ").strip()
        try:
            qty = int(qty_str)
            if qty <= 0:
                raise ValueError
        except ValueError:
            print("  ⚠  Please enter a positive whole number.\n")
            continue

        if ticker in portfolio:
            portfolio[ticker] += qty
            print(f"  ✅  Updated {ticker} → total {portfolio[ticker]} shares.\n")
        else:
            portfolio[ticker] = qty
            print(f"  ✅  Added {qty} share(s) of {ticker}.\n")

    return portfolio


# ── Portfolio Calculation ───────────────────────────────────────────────────────

def calculate_portfolio(portfolio: dict[str, int]) -> list[dict]:
    """Return a list of row dicts with per-stock and total values."""
    rows = []
    for ticker, qty in portfolio.items():
        price = STOCK_PRICES[ticker]
        value = price * qty
        rows.append({
            "ticker":    ticker,
            "quantity":  qty,
            "price_usd": price,
            "value_usd": value,
        })
    # Sort by value descending
    rows.sort(key=lambda r: r["value_usd"], reverse=True)
    return rows


# ── Display Summary ─────────────────────────────────────────────────────────────

def display_summary(rows: list[dict]) -> None:
    total = sum(r["value_usd"] for r in rows)

    print("\n" + "=" * 58)
    print("                  📊  PORTFOLIO SUMMARY")
    print("=" * 58)
    print(f"\n  {'Ticker':<8} {'Qty':>6} {'Price (USD)':>13} {'Value (USD)':>13}  {'%':>6}")
    print("  " + "-" * 52)

    for r in rows:
        pct = (r["value_usd"] / total * 100) if total else 0
        print(
            f"  {r['ticker']:<8}"
            f" {r['quantity']:>6}"
            f" ${r['price_usd']:>11,.2f}"
            f" ${r['value_usd']:>11,.2f}"
            f"  {pct:>5.1f}%"
        )

    print("  " + "-" * 52)
    print(f"  {'TOTAL':<8} {'':>6} {'':>13} ${total:>11,.2f}  100.0%\n")


# ── File Saving ─────────────────────────────────────────────────────────────────

def save_to_txt(rows: list[dict], filename: str) -> None:
    total = sum(r["value_usd"] for r in rows)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(filename, "w") as f:
        f.write("=" * 58 + "\n")
        f.write("   STOCK PORTFOLIO REPORT — CodeAlpha Internship\n")
        f.write(f"   Generated: {timestamp}\n")
        f.write("=" * 58 + "\n\n")

        f.write(f"  {'Ticker':<8} {'Qty':>6} {'Price':>13} {'Value':>13}\n")
        f.write("  " + "-" * 44 + "\n")

        for r in rows:
            f.write(
                f"  {r['ticker']:<8}"
                f" {r['quantity']:>6}"
                f" ${r['price_usd']:>11,.2f}"
                f" ${r['value_usd']:>11,.2f}\n"
            )

        f.write("  " + "-" * 44 + "\n")
        f.write(f"  {'TOTAL':<8} {'':>6} {'':>13} ${total:>11,.2f}\n\n")
        f.write("=" * 58 + "\n")

    print(f"  📄  Report saved → {filename}")


def save_to_csv(rows: list[dict], filename: str) -> None:
    total = sum(r["value_usd"] for r in rows)
    fieldnames = ["ticker", "quantity", "price_usd", "value_usd"]

    with open(filename, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
        writer.writerow({
            "ticker":    "TOTAL",
            "quantity":  "",
            "price_usd": "",
            "value_usd": f"{total:.2f}",
        })

    print(f"  📊  CSV saved      → {filename}")


# ── Main ────────────────────────────────────────────────────────────────────────

def main() -> None:
    print_header()
    print_available_stocks()

    portfolio = get_stock_input()
    rows      = calculate_portfolio(portfolio)
    display_summary(rows)

    # Ask whether to save
    save = input("  Save report? (y/n): ").strip().lower()
    if save == "y":
        ts   = datetime.now().strftime("%Y%m%d_%H%M%S")
        base = os.path.join(OUTPUT_DIR, f"portfolio_{ts}")
        save_to_txt(rows, f"{base}.txt")
        save_to_csv(rows, f"{base}.csv")
        print()

    print("  ✅  Thank you for using the Stock Portfolio Tracker!")
    print("       CodeAlpha Python Internship — Task 2\n")


if __name__ == "__main__":
    main()
