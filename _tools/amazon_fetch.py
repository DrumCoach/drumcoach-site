#!/usr/bin/env python3
"""Fetch Amazon photos, links and prices for the Gear guide.

Reads every `asin:` in _data/gear.yml, asks Amazon's Creators API about them
and writes _data/amazon.json, which the /gear/ page reads when it is built.
Run by .github/workflows/gear-amazon.yml twice a day. See GEAR.md.

Amazon's rules this follows:
- Photos are never saved: only Amazon's own image links are kept, and they are
  replaced on every run (image links may be kept for up to 24 hours).
- Prices are kept for one run only and shown with the time they were fetched.
- No star ratings or reviews: the Creators API doesn't return them, and the
  Associates rules forbid showing them from any other source.

If anything goes wrong, it writes an empty file, so the page falls back to plain
links instead of showing old data. It never fails the build.

Environment (GitHub repository secrets):
  AMAZON_CREDENTIAL_ID, AMAZON_CREDENTIAL_SECRET  from Associates Central > Creators API
  AMAZON_PARTNER_TAG                              your tracking ID, e.g. drumcoach-20
  AMAZON_TOKEN_URL (optional)                     default: North America (credential version 3.1)

Local use:
  python3 _tools/amazon_fetch.py            fetch and write _data/amazon.json
  python3 _tools/amazon_fetch.py --suggest  print likely ASINs for picks without one
"""
import datetime
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

import yaml

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
GEAR = os.path.join(ROOT, "_data", "gear.yml")
OUT = os.path.join(ROOT, "_data", "amazon.json")

API = "https://creatorsapi.amazon/catalog/v1/"
TOKEN_URL = os.environ.get("AMAZON_TOKEN_URL") or "https://api.amazon.com/auth/o2/token"
MARKETPLACE = "www.amazon.com"
ASIN_RE = re.compile(r"^[A-Z0-9]{10}$")
RESOURCES = [
    "images.primary.large",
    "itemInfo.title",
    "offersV2.listings.price",
    "offersV2.listings.availability",
    "offersV2.listings.isBuyBoxWinner",
]


def warn(msg):
    # Shows as a yellow note on the GitHub Actions run.
    print(f"::warning::{msg}" if os.environ.get("GITHUB_ACTIONS") else f"warning: {msg}")


def write(data):
    with open(OUT, "w") as f:
        json.dump(data, f, indent=1, sort_keys=True)
        f.write("\n")


def empty():
    write({"fetched": "", "items": {}})


def post(url, body, headers):
    req = urllib.request.Request(url, data=json.dumps(body).encode(), method="POST")
    req.add_header("Content-Type", "application/json")
    for k, v in headers.items():
        req.add_header(k, v)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def token():
    r = post(TOKEN_URL, {
        "grant_type": "client_credentials",
        "client_id": os.environ["AMAZON_CREDENTIAL_ID"],
        "client_secret": os.environ["AMAZON_CREDENTIAL_SECRET"],
        "scope": "creatorsapi::default",
    }, {})
    return r["access_token"]


def call(op, body, tok):
    body = dict(body, partnerTag=os.environ["AMAZON_PARTNER_TAG"], marketplace=MARKETPLACE)
    for attempt in range(3):
        try:
            return post(API + op, body, {"Authorization": f"Bearer {tok}", "x-marketplace": MARKETPLACE})
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt < 2:  # throttled: wait and retry
                time.sleep(2 + attempt * 3)
                continue
            raise


def picks():
    with open(GEAR) as f:
        for sec in yaml.safe_load(f):
            for item in sec.get("items", []):
                yield item


def first_listing(item):
    listings = (item.get("offersV2") or {}).get("listings") or []
    for l in listings:
        if l.get("isBuyBoxWinner"):
            return l
    return listings[0] if listings else None


def fetch():
    asins, bad = [], []
    for item in picks():
        a = str(item.get("asin") or "").strip()
        if not a:
            continue
        (asins if ASIN_RE.match(a) else bad).append(a)
    for a in bad:
        warn(f"Skipping '{a}' in gear.yml: an ASIN is 10 letters and numbers, like B07XYZ1234.")
    asins = sorted(set(asins))
    if not asins:
        print("No asin: values in _data/gear.yml yet. Nothing to fetch.")
        empty()
        return

    tok = token()
    out = {}
    for i in range(0, len(asins), 10):  # getItems takes up to 10 at a time
        r = call("getItems", {"itemIds": asins[i:i + 10], "resources": RESOURCES}, tok)
        for err in r.get("errors") or []:
            warn(f"Amazon: {err.get('code')}: {err.get('message')}")
        for it in (r.get("itemResults") or {}).get("items") or []:
            row = {"url": it.get("detailPageURL", "")}
            img = (((it.get("images") or {}).get("primary") or {}).get("large") or {})
            if img.get("url"):
                row.update(image=img["url"], w=img.get("width"), h=img.get("height"))
            l = first_listing(it)
            if l:
                money = ((l.get("price") or {}).get("money") or {})
                if money.get("displayAmount"):
                    row["price"] = money["displayAmount"]
                row["in_stock"] = ((l.get("availability") or {}).get("type") == "IN_STOCK")
            out[it["asin"]] = row
        time.sleep(1.1)  # stay under one request a second
    now = datetime.datetime.now(datetime.timezone.utc)
    write({"fetched": now.strftime("%B %-d, %Y at %-I:%M %p UTC"), "items": out})
    print(f"Fetched {len(out)} of {len(asins)} Amazon items.")


def suggest():
    tok = token()
    for item in picks():
        if item.get("asin"):
            continue
        r = call("searchItems", {"keywords": item["q"], "itemCount": 3, "resources": ["itemInfo.title"]}, tok)
        print(f"\n{item['name']}  (searched: {item['q']})")
        res = r.get("searchResult") or r.get("searchResults") or {}
        for it in res.get("items") or []:
            title = (((it.get("itemInfo") or {}).get("title") or {}).get("displayValue") or "")
            print(f"  asin: {it['asin']}   {title[:90]}")
        time.sleep(1.1)


def main():
    need = ["AMAZON_CREDENTIAL_ID", "AMAZON_CREDENTIAL_SECRET", "AMAZON_PARTNER_TAG"]
    missing = [n for n in need if not os.environ.get(n)]
    if "--suggest" in sys.argv:
        if missing:
            sys.exit("Set " + ", ".join(missing) + " first.")
        suggest()
        return
    if missing:
        warn("Amazon keys not set (" + ", ".join(missing) + "). Building without Amazon data.")
        empty()
        return
    try:
        fetch()
    except Exception as e:  # never leave old prices or photo links behind
        warn(f"Amazon fetch failed, building without Amazon data: {e}")
        empty()


if __name__ == "__main__":
    main()
