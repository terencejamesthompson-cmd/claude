#!/usr/bin/env python3
"""Search for a person using the Exa API's "people" category.

Reads the API key from the EXA_API_KEY environment variable (the default
behavior of the exa_py client).

Usage:
    python people_search.py "Jane Doe"
"""

import argparse
import sys

from exa_py import Exa


def search_people(query: str, num_results: int = 10):
    exa = Exa()
    return exa.search(
        query,
        category="people",
        type="auto",
        num_results=num_results,
        contents={"text": True, "highlights": True},
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", help="Name of the person to search for")
    parser.add_argument(
        "--num-results", type=int, default=10, help="Number of results to return"
    )
    args = parser.parse_args()

    results = search_people(args.query, args.num_results)

    for r in results.results:
        print(r.title, r.url)
        entities = getattr(r, "entities", None)
        if entities:
            for entity in entities:
                print(entity)


if __name__ == "__main__":
    sys.exit(main())
