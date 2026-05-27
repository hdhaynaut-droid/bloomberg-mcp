"""
Quick test for get_portfolio_snapshot tool.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from bloomberg_client import BloombergClient
from tools.portfolio_snapshot import get_portfolio_snapshot

client = BloombergClient()
tool = get_portfolio_snapshot(client)

tickers = [
    "AAPL US Equity",
    "MSFT US Equity",
    "NVDA US Equity",
    "GOOGL US Equity",
    "AMZN US Equity",
]
print(f"Fetching portfolio snapshot for {len(tickers)} tickers...\n")

result = tool(tickers)

print(f"Positions: {result['summary']['position_count']} / {result['summary']['requested_count']}")
print(f"Sectors:   {result['summary']['sector_breakdown']}\n")

print(f"  {'Ticker':<20} {'Name':<22} {'Price':>10} {'1D %':>8} {'Mkt Cap':>12}")
print(f"  {'-'*20} {'-'*22} {'-'*10} {'-'*8} {'-'*12}")

for row in result["table"]:
    if "error" in row:
        print(f"  {row['ticker']:<20} ERROR: {row['error']}")
        continue
    print(
        f"  {row['ticker']:<20} "
        f"{str(row.get('Name', 'N/A')):<22} "
        f"{str(row.get('Last Price', 'N/A')):>10} "
        f"{str(row.get('1D Change (%)', 'N/A')):>8} "
        f"{str(row.get('Market Cap', 'N/A')):>12}"
    )

client.disconnect()
