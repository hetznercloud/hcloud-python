from __future__ import annotations

from typing import Any

from ..core import BaseDomain, DomainIdentityMixin
from ..deprecation import DeprecationInfo
from ..prices import Price

__all__ = [
    "InferenceModel",
    "InferenceModelPrices",
    "InferenceModelPricesUnits",
]


class InferenceModel(BaseDomain, DomainIdentityMixin):
    """
    Inference Model Domain.

    See https://docs.hetzner.cloud/reference/hetzner#tag/inference-models

    Experimental:
        Support for the Inference API is experimental, breaking changes may occur within minor releases.
        See https://github.com/hetznercloud/hcloud-python/issues/719 for more details.
    """

    __api_properties__ = (
        "id",
        "name",
        "description",
        "category",
        "tasks",
        "quantization",
        "parameter_size",
        "context_size",
        "deprecation",
        "prices",
    )
    __slots__ = __api_properties__

    def __init__(
        self,
        id: int | None = None,
        name: str | None = None,
        description: str | None = None,
        category: str | None = None,
        tasks: list[str] | None = None,
        quantization: str | None = None,
        parameter_size: str | None = None,
        context_size: int | None = None,
        deprecation: dict[str, Any] | None = None,
        prices: dict[str, Any] | None = None,
    ):
        self.id = id
        self.name = name
        self.description = description
        self.category = category
        self.quantization = quantization
        self.parameter_size = parameter_size
        self.context_size = context_size
        self.tasks = tasks
        self.deprecation = (
            DeprecationInfo.from_dict(deprecation) if deprecation is not None else None
        )
        self.prices = (
            InferenceModelPrices.from_dict(prices) if prices is not None else None
        )


class InferenceModelPrices(BaseDomain):
    """
    Inference Model Prices Domain.

    See https://docs.hetzner.cloud/reference/hetzner#tag/inference-models
    """

    __api_properties__ = (
        "unbatched",
        "batched",
    )
    __slots__ = __api_properties__

    def __init__(
        self,
        unbatched: dict[str, Any],
        batched: dict[str, Any],
    ):
        self.unbatched = InferenceModelPricesUnits.from_dict(unbatched)
        self.batched = InferenceModelPricesUnits.from_dict(batched)


class InferenceModelPricesUnits(BaseDomain):
    """
    Inference Model Prices Units Domain.

    See https://docs.hetzner.cloud/reference/hetzner#tag/inference-models
    """

    __api_properties__ = (
        "input",
        "cached",
        "output",
        "hours",
    )
    __slots__ = __api_properties__

    def __init__(
        self,
        input: dict[str, Any] | None = None,
        cached: dict[str, Any] | None = None,
        output: dict[str, Any] | None = None,
        hours: dict[str, Any] | None = None,
    ):
        self.input = None if input is None else Price.from_dict(input)
        self.cached = None if cached is None else Price.from_dict(cached)
        self.output = None if output is None else Price.from_dict(output)
        self.hours = None if hours is None else Price.from_dict(hours)
