#!/usr/bin/env python3
"""Find holiday ads that are still running after the holiday. Standard library only.

    export OKDATA_API_KEY=okd_...
    python3 stale_ads.py "cyber monday" --country US --pages 6

Searches the Meta Ad Library (Facebook, Instagram, Messenger) for active ads,
keeps the ones whose headline or copy mentions the phrase, and prints them
oldest first with the advertiser and the date each ad was first shown.
"""
import argparse
import json
import os
import re
import urllib.error
import urllib.parse
import urllib.request

URL = "https://api.okdata.online/v1/meta/ads/search"


def page(query, country, cursor=None):
    params = {"query": query, "status": "active", "view": "standard"}
    if country:
        params["country"] = country
    if cursor:
        params["cursor"] = cursor
    req = urllib.request.Request(
        URL + "?" + urllib.parse.urlencode(params),
        headers={"Authorization": "Bearer " + os.environ["OKDATA_API_KEY"]},
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return json.load(resp)
    except urllib.error.HTTPError as err:
        body = json.load(err)
        raise SystemExit(f"{body['code']}: {body.get('message')} (charged: {body.get('charged')})")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("phrase", help='what the ad copy mentions, e.g. "cyber monday"')
    ap.add_argument("--country", default="US", help="ISO country code; empty for all countries")
    ap.add_argument("--pages", type=int, default=3, help="pages to fetch, about 30 ads each (one call per page)")
    args = ap.parse_args()

    ads, cursor, spent = {}, None, 0.0
    for _ in range(args.pages):
        body = page(args.phrase, args.country, cursor)
        spent += float(body["meta"]["billing"]["amount"])
        for ad in body["data"]["items"]:
            ads[ad["id"]] = ad
        cursor = (body.get("page") or {}).get("next_cursor")
        if not cursor:
            break

    pattern = re.compile(r"\s*".join(map(re.escape, args.phrase.split())), re.I)
    hits = [a for a in ads.values()
            if pattern.search((a.get("title") or "") + " " + (a.get("text") or ""))]
    for a in sorted(hits, key=lambda a: a.get("first_shown_at") or ""):
        print((a.get("first_shown_at") or "?")[:10], a["advertiser"]["name"], "|", a.get("title") or "", "|", a["url"])
    print(f"\n{len(hits)} of {len(ads)} active ads mention {args.phrase!r}; "
          f"{len({a['advertiser']['name'] for a in hits})} advertisers; spent ${spent:.3f}")


if __name__ == "__main__":
    main()
