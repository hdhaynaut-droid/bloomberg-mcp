"""
Quick test for get_segment_data tool.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from bloomberg_client import BloombergClient
from tools.segment_data import get_segment_data

client = BloombergClient()
tool = get_segment_data(client)

ticker = "MSFT US Equity"
print(f"Fetching business segment data for {ticker}...\n")

business = tool(ticker, segment_type="business", period_type="ANNUAL", num_periods=3)
if "error" in business:
    print(f"ERROR: {business['error']}")
else:
    print(f"Name: {business.get('name')}  Currency: {business.get('currency')}")
    print(f"Segments: {len(business.get('by_segment', {}))}\n")
    for segment, periods in business.get("by_segment", {}).items():
        print(f"  {segment}")
        for p in periods:
            print(f"    {p.get('period', 'N/A'):<12} revenue={p.get('revenue')}  pct={p.get('pct_of_total')}")

print(f"\nFetching geographic segment data for {ticker}...\n")

geo = tool(ticker, segment_type="geographic", period_type="ANNUAL", num_periods=3)
if "error" in geo:
    print(f"ERROR: {geo['error']}")
else:
    for segment, periods in geo.get("by_segment", {}).items():
        print(f"  {segment}")
        for p in periods:
            print(f"    {p.get('period', 'N/A'):<12} revenue={p.get('revenue')}  pct={p.get('pct_of_total')}")

client.disconnect()
