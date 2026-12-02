from __future__ import annotations

from typing import TYPE_CHECKING, Any

from ..core import BaseDomain, DomainIdentityMixin
from ..deprecation import DeprecationInfo
from ..inference_token_types import BoundInferenceTokenType, InferenceTokenType
from ..prices import Price

if TYPE_CHECKING:
    from .client import BoundInferenceToken

__all__ = [
    "InferenceToken",
    "InferenceTokenCostCap",
    "InferenceTokenModel",
    "InferenceTokenModelUsages",
    "InferenceTokenModelUsageUnits",
    "InferenceTokenModelUsage",
    "CreateInferenceTokenResponse",
]


class InferenceToken(BaseDomain, DomainIdentityMixin):
    """
    Inference Token Domain.

    See https://docs.hetzner.cloud/reference/hetzner#tag/inference-tokens

    Experimental:
        Support for the Inference API is experimental, breaking changes may occur within minor releases.
        See https://github.com/hetznercloud/hcloud-python/issues/719 for more details.
    """

    __api_properties__ = (
        "id",
        "name",
        "labels",
        "inference_token_type",
        "key_prefix",
        "cost_cap",
        "usage",
        "created",
    )
    __slots__ = __api_properties__

    def __init__(
        self,
        id: int | None = None,
        name: str | None = None,
        labels: dict[str, str] | None = None,
        inference_token_type: (
            BoundInferenceTokenType | InferenceTokenType | None
        ) = None,
        key_prefix: str | None = None,
        cost_cap: InferenceTokenCostCap | None = None,
        usage: dict[str, Any] | None = None,
        created: str | None = None,
    ):
        self.id = id
        self.name = name
        self.labels = labels
        self.inference_token_type = inference_token_type
        self.key_prefix = key_prefix
        self.cost_cap = cost_cap
        self.usage = None if usage is None else Price.from_dict(usage)
        self.created = self._parse_datetime(created)


class InferenceTokenCostCap(BaseDomain):
    """
    Inference Token Cost Cap Domain.
    """

    __api_properties__ = ("net",)
    __slots__ = __api_properties__

    def __init__(
        self,
        net: str,
    ):
        self.net = net


class InferenceTokenModel(BaseDomain, DomainIdentityMixin):
    """
    Inference Token Model Domain.

    See https://docs.hetzner.cloud/reference/hetzner#tag/inference-tokens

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
        # Inference Token model specific
        "inference_token",
        "request_limit",
        "usages",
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
        # Inference Token Model specific
        inference_token: BoundInferenceToken | InferenceToken | None = None,
        request_limit: int | None = None,
        usages: dict[str, Any] | None = None,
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
        # Inference Token Model specific
        self.inference_token = inference_token
        self.request_limit = request_limit
        self.usages = (
            None if usages is None else InferenceTokenModelUsages.from_dict(usages)
        )


class InferenceTokenModelUsages(BaseDomain):
    """
    Inference Token Model Usages Domain.

    See https://docs.hetzner.cloud/reference/hetzner#tag/inference-tokens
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
        self.unbatched = InferenceTokenModelUsageUnits.from_dict(unbatched)
        self.batched = InferenceTokenModelUsageUnits.from_dict(batched)


class InferenceTokenModelUsageUnits(BaseDomain):
    """
    Inference Token Model Usage Units Domain.

    See https://docs.hetzner.cloud/reference/hetzner#tag/inference-tokens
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
        self.input = (
            None if input is None else InferenceTokenModelUsage.from_dict(input)
        )
        self.cached = (
            None if cached is None else InferenceTokenModelUsage.from_dict(cached)
        )
        self.output = (
            None if output is None else InferenceTokenModelUsage.from_dict(output)
        )
        self.hours = (
            None if hours is None else InferenceTokenModelUsage.from_dict(hours)
        )


class InferenceTokenModelUsage(BaseDomain):
    """
    Inference Token Model Usage Domain.

    See https://docs.hetzner.cloud/reference/hetzner#tag/inference-tokens
    """

    __api_properties__ = (
        "amount",
        "usage",
    )
    __slots__ = __api_properties__

    def __init__(
        self,
        amount: str,
        usage: dict[str, Any],
    ):
        self.amount = amount
        self.usage = Price.from_dict(usage)


class CreateInferenceTokenResponse(BaseDomain):
    """
    Create Inference Token Response Domain.

    The key of the Inference Token is only returned once, and cannot be retrieved again.
    """

    __api_properties__ = (
        "inference_token",
        "key",
    )
    __slots__ = __api_properties__

    def __init__(
        self,
        inference_token: BoundInferenceToken,
        key: str,
    ):
        self.inference_token = inference_token
        self.key = key
