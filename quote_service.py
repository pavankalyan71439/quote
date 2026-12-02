"""Fetches random quotes from external APIs."""
import requests

PRIMARY_URL = "https://zenquotes.io/api/random"      # returns [{"q":..., "a":...}]
FALLBACK_URL = "https://dummyjson.com/quotes/random"  # returns {"quote":..., "author":...}
TIMEOUT = 5


class QuoteFetchError(Exception):
    pass


def _from_zenquotes():
    resp = requests.get(PRIMARY_URL, timeout=TIMEOUT)
    resp.raise_for_status()
    data = resp.json()[0]
    return data["q"], data["a"]


def _from_dummyjson():
    resp = requests.get(FALLBACK_URL, timeout=TIMEOUT)
    resp.raise_for_status()
    data = resp.json()
    return data["quote"], data["author"]


def fetch_random_quote():
    """Return (text, author). Tries the primary API, then the fallback."""
    for source in (_from_zenquotes, _from_dummyjson):
        try:
            return source()
        except (requests.RequestException, KeyError, IndexError, ValueError):
            continue
    raise QuoteFetchError("Could not fetch a quote from any API.")
