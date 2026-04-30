"""Tiny HTTP fetch helper.

Demonstrates a common bug: calling `requests.get` without a timeout.
A misbehaving / silent peer can hang the caller forever.
"""

from __future__ import annotations

import requests


def fetch_text(url: str) -> str:
    """Fetch the body of `url` as text.

    BUG: no timeout passed -> can block indefinitely on a slow/silent server.
    """
    response = requests.get(url)
    response.raise_for_status()
    return response.text
