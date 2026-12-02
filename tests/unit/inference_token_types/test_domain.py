from __future__ import annotations

import pytest

from hcloud.inference_token_types import InferenceTokenType


@pytest.mark.parametrize(
    "value",
    [
        (InferenceTokenType(id=1),),
    ],
)
def test_eq(value):
    assert value.__eq__(value)
