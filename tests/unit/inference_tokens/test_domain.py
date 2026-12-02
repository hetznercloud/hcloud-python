from __future__ import annotations

import pytest

from hcloud.inference_tokens import (
    InferenceToken,
    InferenceTokenModel,
)


@pytest.mark.parametrize(
    "value",
    [
        (InferenceToken(id=1),),
        (InferenceTokenModel(id=1),),
    ],
)
def test_eq(value):
    assert value.__eq__(value)
