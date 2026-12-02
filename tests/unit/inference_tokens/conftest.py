from __future__ import annotations

import pytest


@pytest.fixture()
def inference_token1():
    return {
        "id": 42,
        "name": "inference-token1",
        "labels": {"key": "value"},
        "inference_token_type": {
            "id": 1,
            "name": "usgb",
            "kind": "usage_based",
            "description": "Usage-based",
            "available": True,
            "deprecation": None,
            "prices": {
                "hourly": {"net": "0.0000", "gross": "0.0000"},
                "monthly": {"net": "0.0000", "gross": "0.0000"},
            },
        },
        "key_prefix": "hit_a1b2c3d4",
        "cost_cap": {"net": "100.0000", "gross": "119.0000"},
        "usage": {"net": "4.0000", "gross": "4.7600"},
        "created": "2026-09-14T08:12:33Z",
    }


@pytest.fixture()
def inference_token2():
    return {
        "id": 43,
        "name": "inference-token2",
        "labels": {},
        "inference_token_type": {
            "id": 2,
            "name": "subs",
            "kind": "subscription",
            "description": "Subscription",
            "available": True,
            "deprecation": None,
            "prices": {
                "hourly": {"net": "0.0274", "gross": "0.0327"},
                "monthly": {"net": "20.0006", "gross": "23.8007"},
            },
        },
        "key_prefix": "hit_e5f6g7h8",
        "cost_cap": None,
        "usage": {"net": "0.0000", "gross": "0.0000"},
        "created": "2026-09-15T10:00:00Z",
    }


@pytest.fixture()
def inference_token_model1():
    return {
        "id": 7,
        "name": "Qwen/Qwen3.8-27B",
        "description": "Qwen3.8 27B",
        "category": "public",
        "quantization": "BF16",
        "parameter_size": "27B",
        "context_size": 32768,
        "tasks": ["chat", "code", "tool_calling"],
        "deprecation": None,
        "inference_token": 42,
        "request_limit": 100,
        "usages": {
            "unbatched": {
                "input": {
                    "amount": "12400000.000",
                    "usage": {"net": "3.1000", "gross": "3.6890"},
                },
                "cached": {
                    "amount": "800000.000",
                    "usage": {"net": "0.0400", "gross": "0.0476"},
                },
                "output": {
                    "amount": "3100000.000",
                    "usage": {"net": "1.8600", "gross": "2.2134"},
                },
                "hours": None,
            },
            "batched": {
                "input": None,
                "cached": None,
                "output": None,
                "hours": None,
            },
        },
    }


@pytest.fixture()
def inference_token_model2():
    return {
        "id": 8,
        "name": "openai/whisper-large-v3",
        "description": "whisper large-v3",
        "category": "public",
        "quantization": None,
        "parameter_size": None,
        "context_size": None,
        "tasks": None,
        "deprecation": {
            "unavailable_after": "2026-12-01T00:00:00+00:00",
            "announced": "2026-09-01T00:00:00+00:00",
        },
        "inference_token": 42,
        "request_limit": 10,
        "usages": {
            "unbatched": {
                "input": None,
                "cached": None,
                "output": None,
                "hours": {
                    "amount": "3600.000",
                    "usage": {"net": "0.1000", "gross": "0.1190"},
                },
            },
            "batched": {
                "input": None,
                "cached": None,
                "output": None,
                "hours": None,
            },
        },
    }
