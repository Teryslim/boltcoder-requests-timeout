"""Regression test: fetch_text must pass a timeout to requests.get.

Strategy: monkeypatch requests.get with a spy; assert `timeout` kwarg is set
to a sane finite value. Fails on broken state (no timeout), passes after fix.
"""

from __future__ import annotations

import pytest

import fetcher


class _FakeResponse:
    text = "ok"

    def raise_for_status(self) -> None:  # pragma: no cover - trivial
        return None


def test_fetch_text_passes_timeout(monkeypatch):
    captured = {}

    def fake_get(url, *args, **kwargs):
        captured["url"] = url
        captured["timeout"] = kwargs.get("timeout")
        return _FakeResponse()

    monkeypatch.setattr(fetcher.requests, "get", fake_get)

    body = fetcher.fetch_text("https://example.invalid/x")

    assert body == "ok"
    assert captured["url"] == "https://example.invalid/x"
    assert captured["timeout"] is not None, "fetch_text must pass a timeout to requests.get"
    assert isinstance(captured["timeout"], (int, float, tuple))
    if isinstance(captured["timeout"], (int, float)):
        assert 0 < captured["timeout"] <= 60
