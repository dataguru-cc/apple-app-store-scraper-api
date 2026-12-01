"""Apple App Store scraper API: DataGuru Python SDK example.

Runs DataGuru's Apple App Store APIs and prints the JSON they return:
  - Apple App Store App Details: $0.0022 per successful request ($2.20 per 1,000)
  - Apple App Store Search: $0.0012 per successful request ($1.20 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py applestore-app
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def applestore_app(dg):
    """Apple App Store App Details: Scrape Apple App Store app metadata, pricing, in-app purchases, ratings, version history, screenshots, video previews, privacy nutrition labels, reviews, and related apps."""
    return dg.call(
        "applestore-app",
        target="1232780281",
    )


def applestore_search(dg):
    """Apple App Store Search: Search the Apple App Store by keyword and scrape app results including bundle ID, title, developer, ratings, pricing, screenshots, and promo videos."""
    return dg.call(
        "applestore-search",
        query="notion",
    )


EXAMPLES = {
    "applestore-app": applestore_app,
    "applestore-search": applestore_search,
}
DEFAULT = ['applestore-app', 'applestore-search']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
