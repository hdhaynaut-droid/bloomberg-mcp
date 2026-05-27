"""
Quick test for get_earnings_calendar tool.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from bloomberg_client import BloombergClient
from tools.earnings_calendar import get_earnings_calendar

client = BloombergClient()
tool = get_earnings_calendar(client)

tickers = ["AAPL US Equity", "MSFT US Equity", "NVDA US Equity"]
print(f"Fetching earnings calendar for: {tickers}\n")

result = tool(tickers)

print("=== By company ===")
for ticker, data in result["companies"].items():
    print(f"\n{ticker}")
    if "error" in data:
        print(f"  ERROR: {data['error']}")
        continue
    for label, value in data.items():
        print(f"  {label:<25} {value}")

print("\n=== Calendar (sorted by expected report date) ===")
for entry in result["calendar"]:
    print(
        f"  {entry.get('Expected Report Date', 'N/A'):<12} "
        f"{entry['ticker']:<20} "
        f"{entry.get('Name', 'N/A')}"
    )

client.disconnect()
