"""
Quick test for get_board_members tool.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from bloomberg_client import BloombergClient
from tools.board_members import get_board_members

client = BloombergClient()
tool = get_board_members(client)

tickers = ["AAPL US Equity", "MSFT US Equity"]
print(f"Fetching board members for: {tickers}\n")

result = tool(tickers, board_only=True)

for ticker, info in result["companies"].items():
    if "error" in info:
        print(f"{ticker}: ERROR — {info['error']}\n")
        continue

    print(f"{ticker} — {info.get('company_name')} ({info.get('member_count')} members)")
    for member in info.get("members", []):
        print(f"  {member.get('name', 'N/A'):<30} {member.get('title', 'N/A')}")
    print()

client.disconnect()
