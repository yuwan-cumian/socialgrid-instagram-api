"""Minimal CLI for SocialGrid API (`socialgrid healthz`, `socialgrid ig-profile nike`, etc.)."""
from __future__ import annotations

import argparse
import json
import sys

from .client import SocialGridClient


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="socialgrid", description="SocialGrid Public Data API CLI")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("healthz", help="Check API gateway health (free, no key)")
    sub.add_parser("usage", help="Check remaining call balance (free)")
    p_prof = sub.add_parser("ig-profile", help="Fetch public Instagram profile JSON")
    p_prof.add_argument("target")
    p_reels = sub.add_parser("ig-reels", help="Fetch Instagram Reels with save_count & share_count")
    p_reels.add_argument("username")
    p_country = sub.add_parser("ig-country", help="Fetch Instagram Account Based-In country")
    p_country.add_argument("target")
    p_contacts = sub.add_parser("ig-contacts", help="Extract public Instagram creator emails, WhatsApp & bio links")
    p_contacts.add_argument("username")
    p_ads = sub.add_parser("meta-ads", help="Search Meta Ad Library creatives")
    p_ads.add_argument("query")
    p_ads.add_argument("--country", default="US")
    p_li = sub.add_parser("li-company", help="Fetch LinkedIn company headcount & metadata")
    p_li.add_argument("slug")

    args = parser.parse_args(argv)
    client = SocialGridClient()
    if args.cmd == "healthz":
        res = client.healthz()
    elif args.cmd == "usage":
        res = client.usage()
    elif args.cmd == "ig-profile":
        res = client.ig_profile(args.target)
    elif args.cmd == "ig-reels":
        res = client.ig_reels(args.username)
    elif args.cmd == "ig-country":
        res = client.ig_account_country(args.target)
    elif args.cmd == "ig-contacts":
        res = client.ig_creator_contacts(args.username)
    elif args.cmd == "meta-ads":
        res = client.meta_ads_search(args.query, country=args.country)
    elif args.cmd == "li-company":
        res = client.linkedin_company(args.slug)
    else:
        return 2

    print(json.dumps(res, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
