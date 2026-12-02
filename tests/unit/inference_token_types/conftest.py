from __future__ import annotations

import pytest


@pytest.fixture()
def inference_token_type1():
    return {
        "id": 1,
        "name": "usgb",
        "kind": "usage_based",
        "description": "Usage-based",
        "available": True,
        "deprecation": {
            "announced": "2026-09-01T00:00:00Z",
            "unavailable_after": "2026-12-01T00:00:00Z",
        },
        "prices": {
            "hourly": {"net": "0.0000", "gross": "0.0000"},
            "monthly": {"net": "0.0000", "gross": "0.0000"},
        },
    }


@pytest.fixture()
def inference_token_type2():
    return {
        "id": 2,
        "name": "subs",
        "kind": "subscription",
        "description": "Subscription",
        "available": False,
        "deprecation": None,
        "prices": {
            "hourly": {"net": "0.0274", "gross": "0.0327"},
            "monthly": {"net": "20.0006", "gross": "23.8007"},
        },
    }
