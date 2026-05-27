"""
Quick test for get_annual_report tool.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from bloomberg_client import BloombergClient
from tools.annual_report import get_annual_report

client = BloombergClient()
tool = get_annual_report(client)

ticker = "AAPL US Equity"
print(f"Fetching latest 10-K for {ticker}...\n")

result = tool(ticker, form_type="10-K", download=True)

for key in (
    "company_name", "cik", "form_type", "filing_date", "report_date",
    "document_url", "local_file", "file_size_bytes", "error", "download_error",
):
    if key in result:
        print(f"  {key}: {result[key]}")

client.disconnect()
