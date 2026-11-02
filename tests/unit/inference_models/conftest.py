from __future__ import annotations

import pytest


@pytest.fixture()
def inference_model1():
    return {
        "id": 7,
        "name": "Qwen/Qwen3.8-27B",
        "description": "Qwen3.8 27B",
        "category": "public",
        "quantization": "BF16",
        "parameter_size": "27B",
        "context_size": 32768,
        "tasks": ["chat", "code", "tool_calling"],
        "icon": None,
        "deprecation": {
            "unavailable_after": "2026-12-01T00:00:00+00:00",
            "announced": "2026-09-01T00:00:00+00:00",
        },
        "prices": {
            "unbatched": {
                "input": {"net": "0.2500", "gross": "0.2975"},
                "cached": {"net": "0.0500", "gross": "0.0595"},
                "output": {"net": "0.6000", "gross": "0.7140"},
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
def inference_model2():
    return {
        "id": 8,
        "name": "openai/whisper-large-v3",
        "description": "whisper large-v3",
        "category": "public",
        "quantization": None,
        "parameter_size": None,
        "context_size": None,
        "tasks": None,
        "icon": None,
        "deprecation": None,
        "prices": {
            "unbatched": {
                "input": None,
                "cached": None,
                "output": None,
                "hours": {"net": "0.1000", "gross": "0.1190"},
            },
            "batched": {
                "input": None,
                "cached": None,
                "output": None,
                "hours": None,
            },
        },
    }
