"""
Quick test for get_dividends tool.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from bloomberg_client import BloombergClient
from tools.dividends import get_dividends

client = BloombergClient()
tool = get_dividends(client)

tickers = ["AAPL US Equity", "KO US Equity"]
print(f"Fetching dividends for: {tickers}\n")

result = tool(tickers, include_history=True, num_history=5)

for ticker, data in result.items():
    print(f"\n{ticker}")
    if "error" in data:
        print(f"  ERROR: {data['error']}")
        continue

    print("  Snapshot:")
    for label, value in data["snapshot"].items():
        print(f"    {label:<30} {value}")

    if "history" in data:
        print("  History:")
        for row in data["history"]:
            ex_date = row.get("Ex-Date", "N/A")
            amount = row.get("Dividend Amount", "N/A")
            print(f"    {ex_date:<12} {amount}")

client.disconnect()
