from __future__ import annotations

import pytest

from hcloud.prices import Price


@pytest.mark.parametrize(
    "value",
    [
        (Price(**{"net": "20.0006", "gross": "23.8007"}),),
    ],
)
def test_eq(value):
    assert value.__eq__(value)


def test_from_dict():
    o = Price.from_dict({"net": "20.0006", "gross": "23.8007"})

    assert o.net == "20.0006"
    assert o.gross == "23.8007"
