"""Tiny HTTP fetch helper.

Always passes a finite timeout to `requests.get` so a slow/silent peer
cannot hang the caller forever.
"""

from __future__ import annotations

import requests

DEFAULT_TIMEOUT_SECONDS: float = 10.0


def fetch_text(url: str, timeout: float | tuple[float, float] = DEFAULT_TIMEOUT_SECONDS) -> str:
    """Fetch the body of `url` as text.

    `timeout` is required at the requests layer; defaults to a sane finite
    value. Pass a `(connect, read)` tuple for finer control.
    """
    response = requests.get(url, timeout=timeout)
    response.raise_for_status()
    return response.text
