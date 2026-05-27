"""
Quick test for get_consensus_estimates tool.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from bloomberg_client import BloombergClient
from tools.consensus_estimates import get_consensus_estimates

client = BloombergClient()
tool = get_consensus_estimates(client)

tickers = ["AAPL US Equity", "MSFT US Equity"]
print(f"Fetching consensus estimates for: {tickers}\n")

result = tool(tickers, num_years=2)

for ticker, data in result.items():
    print(f"\n{ticker}")
    if "error" in data:
        print(f"  ERROR: {data['error']}")
        continue

    print(f"  Name:     {data.get('name')}")
    print(f"  Currency: {data.get('currency')}")

    for period, metrics in data.get("estimates", {}).items():
        print(f"\n  {period} (period end: {metrics.get('fiscal_period_end')})")
        for metric_name in ("revenue", "ebitda", "eps", "net_income"):
            block = metrics.get(metric_name, {})
            mean = block.get("mean")
            analysts = block.get("analysts")
            if mean is not None or analysts is not None:
                print(
                    f"    {metric_name:<12} mean={mean!s:<12} "
                    f"high={block.get('high')!s:<12} low={block.get('low')!s:<12} "
                    f"analysts={analysts}"
                )

client.disconnect()
