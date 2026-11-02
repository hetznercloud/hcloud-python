from __future__ import annotations

from typing import TYPE_CHECKING, Any, NamedTuple

from ..core import BoundModelBase, Meta, ResourceClientBase
from .domain import InferenceTokenType

if TYPE_CHECKING:
    from .._client import Client

__all__ = [
    "BoundInferenceTokenType",
    "InferenceTokenTypesPageResult",
    "InferenceTokenTypesClient",
]


class BoundInferenceTokenType(BoundModelBase[InferenceTokenType], InferenceTokenType):
    _client: InferenceTokenTypesClient

    model = InferenceTokenType


class InferenceTokenTypesPageResult(NamedTuple):
    inference_token_types: list[BoundInferenceTokenType]
    meta: Meta


class InferenceTokenTypesClient(ResourceClientBase):
    """
    A client for the Inference Token Types API.

    See https://docs.hetzner.cloud/reference/hetzner#tag/inference-token-types

    Experimental:
        Support for the Inference API is experimental, breaking changes may occur within minor releases.
        See https://github.com/hetznercloud/hcloud-python/issues/719 for more details.
    """

    _base_url = "/inference_token_types"

    def __init__(self, client: Client):
        super().__init__(client)
        self._client = client._client_hetzner

    def get_by_id(self, id: int) -> BoundInferenceTokenType:
        """
        Returns a specific Inference Token Type.

        See https://docs.hetzner.cloud/reference/hetzner#tag/inference-token-types/get_inference_token_type

        :param id: ID of the Inference Token Type.

        Experimental:
            Support for the Inference API is experimental, breaking changes may occur within minor releases.
            See https://github.com/hetznercloud/hcloud-python/issues/719 for more details.
        """
        response = self._client.request(
            method="GET",
            url=f"{self._base_url}/{id}",
        )
        return BoundInferenceTokenType(self, response["inference_token_type"])

    def get_by_name(self, name: str) -> BoundInferenceTokenType | None:
        """
        Returns a specific Inference Token Type.

        See https://docs.hetzner.cloud/reference/hetzner#tag/inference-token-types/list_inference_token_types

        :param name: Name of the Inference Token Type.

        Experimental:
            Support for the Inference API is experimental, breaking changes may occur within minor releases.
            See https://github.com/hetznercloud/hcloud-python/issues/719 for more details.
        """
        return self._get_first_by(self.get_list, name=name)

    def get_list(
        self,
        *,
        name: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
    ) -> InferenceTokenTypesPageResult:
        """
        Returns a paginated list of Inference Token Types for a specific page.

        See https://docs.hetzner.cloud/reference/hetzner#tag/inference-token-types/list_inference_token_types

        :param name: Name of the Inference Token Type.
        :param page: Page number to return.
        :param per_page: Maximum number of entries returned per page.

        Experimental:
            Support for the Inference API is experimental, breaking changes may occur within minor releases.
            See https://github.com/hetznercloud/hcloud-python/issues/719 for more details.
        """
        params: dict[str, Any] = {}
        if name is not None:
            params["name"] = name
        if page is not None:
            params["page"] = page
        if per_page is not None:
            params["per_page"] = per_page

        response = self._client.request(
            method="GET",
            url=f"{self._base_url}",
            params=params,
        )
        return InferenceTokenTypesPageResult(
            inference_token_types=[
                BoundInferenceTokenType(self, o)
                for o in response["inference_token_types"]
            ],
            meta=Meta.parse_meta(response),
        )

    def get_all(
        self,
        *,
        name: str | None = None,
    ) -> list[BoundInferenceTokenType]:
        """
        Returns all Inference Token Types.

        See https://docs.hetzner.cloud/reference/hetzner#tag/inference-token-types/list_inference_token_types

        :param name: Name of the Inference Token Type.

        Experimental:
            Support for the Inference API is experimental, breaking changes may occur within minor releases.
            See https://github.com/hetznercloud/hcloud-python/issues/719 for more details.
        """
        return self._iter_pages(
            self.get_list,
            name=name,
        )
