from __future__ import annotations

from typing import Any, Literal

from ..core import BaseDomain, DomainIdentityMixin
from ..deprecation import DeprecationInfo
from ..prices import Price

__all__ = [
    "InferenceTokenType",
    "InferenceTokenTypeKind",
    "InferenceTokenTypePrices",
]


InferenceTokenTypeKind = Literal[
    "usage_based",
    "subscription",
]


class InferenceTokenType(BaseDomain, DomainIdentityMixin):
    """
    Inference Token Type Domain.

    See https://docs.hetzner.cloud/reference/hetzner#inference-token-types.

    Experimental:
        Support for the Inference API is experimental, breaking changes may occur within minor releases.
        See https://github.com/hetznercloud/hcloud-python/issues/719 for more details.
    """

    __api_properties__ = (
        "id",
        "name",
        "kind",
        "description",
        "available",
        "deprecation",
        "prices",
    )
    __slots__ = __api_properties__

    def __init__(
        self,
        id: int | None = None,
        name: str | None = None,
        description: str | None = None,
        kind: InferenceTokenTypeKind | None = None,
        available: bool | None = None,
        deprecation: dict[str, Any] | None = None,
        prices: dict[str, Any] | None = None,
    ):
        self.id = id
        self.name = name
        self.kind = kind
        self.description = description
        self.available = available
        self.deprecation = (
            DeprecationInfo.from_dict(deprecation) if deprecation is not None else None
        )
        self.prices = (
            InferenceTokenTypePrices.from_dict(prices) if prices is not None else None
        )


class InferenceTokenTypePrices(BaseDomain):
    """
    Inference Token Type Prices Domain.

    See https://docs.hetzner.cloud/reference/hetzner#tag/inference-token-types
    """

    __api_properties__ = (
        "hourly",
        "monthly",
    )
    __slots__ = __api_properties__

    def __init__(
        self,
        hourly: dict[str, Any],
        monthly: dict[str, Any],
    ):
        self.hourly = Price.from_dict(hourly)
        self.monthly = Price.from_dict(monthly)
