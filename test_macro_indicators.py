"""
Quick test for get_macro_indicators tool.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from bloomberg_client import BloombergClient
from tools.macro_indicators import get_macro_indicators

client = BloombergClient()
tool = get_macro_indicators(client)

tickers = [
    "CL1 Comdty",
    "EURUSD Curncy",
    "USGG10YR Index",
]
start_date = "20250101"
end_date = "20260524"

print(f"Fetching macro indicators for: {tickers}")
print(f"Date range: {start_date} to {end_date}\n")

result = tool(tickers, start_date, end_date, periodicity="DAILY")

for ticker, info in result["indicators"].items():
    print(f"{ticker} ({info.get('asset_class', 'error')})")
    if "error" in info:
        print(f"  ERROR: {info['error']}\n")
        continue

    summary = info.get("summary", {})
    print(f"  Observations: {summary.get('observations')}")
    print(f"  Latest:       {summary.get('latest')}")
    print(f"  Period chg:   {summary.get('period_change')} ({summary.get('period_change_pct')}%)")

    data = info.get("data", [])
    if data:
        print(f"  First row:    {data[0]}")
        print(f"  Last row:     {data[-1]}")
    print()

client.disconnect()
