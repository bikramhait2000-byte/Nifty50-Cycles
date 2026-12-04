#!/usr/bin/env python3
"""
Daily auto-updater for Nifty 50 2026-2027 Cycle Dashboard.
Runs via GitHub Actions Mon-Fri at 4:15 PM IST (10:45 UTC) after NSE close.
Uses Python standard library only (zero pip installs required).
"""
import json
import os
import urllib.request
from datetime import datetime, timezone, timedelta

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "cycle_data.json")
IST = timezone(timedelta(hours=5, minutes=30))


def fetch_yahoo_nsei():
    """Fetch recent daily closes for Nifty 50 (^NSEI) - matches official NSE / Investing.com close."""
    url = "https://query1.finance.yahoo.com/v8/finance/chart/%5ENSEI?range=3mo&interval=1d"
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/126.0 Safari/537.36",
            "Accept": "application/json",
        },
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        payload = json.loads(resp.read().decode("utf-8"))
    result = payload["chart"]["result"][0]
    timestamps = result["timestamp"]
    closes = result["indicators"]["quote"][0]["close"]
    rows = []
    for ts, close in zip(timestamps, closes):
        if close is None:
            continue
        dt_ist = datetime.fromtimestamp(ts, tz=IST).strftime("%Y-%m-%d")
        rows.append((dt_ist, round(float(close), 2)))
    return rows


def main():
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    fetched = fetch_yahoo_nsei()
    if not fetched:
        raise RuntimeError("No Nifty 50 data returned from Yahoo Finance.")

    # Merge into actuals_2026_2027
    act_map = {d: p for d, p in data["actuals_2026_2027"]}
    rec_map = {d: p for d, p in data.get("recent_closes", [])}

    added = 0
    for d, p in fetched:
        if d >= "2026-01-01" and d <= "2027-12-31":
            if d not in act_map or act_map[d] != p:
                added += 1
            act_map[d] = p
        rec_map[d] = p

    data["actuals_2026_2027"] = sorted([[d, p] for d, p in act_map.items()], key=lambda x: x[0])
    data["recent_closes"] = sorted([[d, p] for d, p in rec_map.items()], key=lambda x: x[0])[-220:]
    data["last_updated_ist"] = datetime.now(IST).strftime("%Y-%m-%d %H:%M IST")
    data["data_source"] = "Auto-updated daily via NSE/Yahoo Finance (^NSEI)"

    with open(DATA_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, separators=(",", ":"))

    latest_d, latest_p = data["actuals_2026_2027"][-1]
    print(f"Updated successfully: latest close {latest_d} = {latest_p} (changes: {added})")


if __name__ == "__main__":
    main()
