from __future__ import annotations

import pytest

from hcloud.inference_models import (
    InferenceModel,
    InferenceModelPrices,
    InferenceModelPricesUnits,
)


@pytest.mark.parametrize(
    "value",
    [
        (InferenceModel(id=1),),
        (
            InferenceModelPrices(
                unbatched={"input": {"net": "1.0000", "gross": "1.1900"}},
                batched={},
            ),
        ),
        (InferenceModelPricesUnits(hours={"net": "1.0000", "gross": "1.1900"}),),
    ],
)
def test_eq(value):
    assert value.__eq__(value)
