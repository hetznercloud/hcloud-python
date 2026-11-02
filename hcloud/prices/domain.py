from __future__ import annotations

from ..core import BaseDomain

__all__ = [
    "Price",
]


class Price(BaseDomain):
    """
    Price Domain.
    """

    __api_properties__ = (
        "net",
        "gross",
    )
    __slots__ = __api_properties__

    def __init__(
        self,
        net: str,
        gross: str,
    ):
        self.net = net
        self.gross = gross
