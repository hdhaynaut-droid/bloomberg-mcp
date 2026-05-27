"""
Quick test for get_risk_metrics tool.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from bloomberg_client import BloombergClient
from tools.risk import get_risk_metrics

client = BloombergClient()
tool = get_risk_metrics(client)

tickers = ["AAPL US Equity", "MSFT US Equity", "TSLA US Equity", "NVDA US Equity"]
print(f"Fetching risk metrics for: {tickers}\n")

result = tool(tickers)

print(f"  {'Ticker':<20} {'Beta':>8} {'Vol 10D':>10} {'Vol 30D':>10} {'Vol 90D':>10} {'Vol 260D':>10} {'Mkt Cap':>14}")
print(f"  {'-'*20} {'-'*8} {'-'*10} {'-'*10} {'-'*10} {'-'*10} {'-'*14}")

for row in result["table"]:
    if "error" in row:
        print(f"  {row['ticker']:<20} ERROR: {row['error']}")
        continue
    print(
        f"  {row['ticker']:<20} "
        f"{str(row.get('Beta', 'N/A')):>8} "
        f"{str(row.get('Volatility 10D (%)', 'N/A')):>10} "
        f"{str(row.get('Volatility 30D (%)', 'N/A')):>10} "
        f"{str(row.get('Volatility 90D (%)', 'N/A')):>10} "
        f"{str(row.get('Volatility 260D (%)', 'N/A')):>10} "
        f"{str(row.get('Market Cap', 'N/A')):>14}"
    )

print("\nSummary (Median):")
for label, value in result["summary"]["Median"].items():
    print(f"  {label:<22} {value}")

client.disconnect()
