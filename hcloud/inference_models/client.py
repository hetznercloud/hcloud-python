from __future__ import annotations

from typing import TYPE_CHECKING, Any, NamedTuple

from ..core import BoundModelBase, Meta, ResourceClientBase
from .domain import InferenceModel

if TYPE_CHECKING:
    from .._client import Client

__all__ = [
    "BoundInferenceModel",
    "InferenceModelsPageResult",
    "InferenceModelsClient",
]


class BoundInferenceModel(BoundModelBase[InferenceModel], InferenceModel):
    _client: InferenceModelsClient

    model = InferenceModel


class InferenceModelsPageResult(NamedTuple):
    inference_models: list[BoundInferenceModel]
    meta: Meta


class InferenceModelsClient(ResourceClientBase):
    """
    A client for the Inference Models API.

    See https://docs.hetzner.cloud/reference/hetzner#tag/inference-models

    Experimental:
      Support for the Inference API is experimental, breaking changes may occur within minor releases.
      See https://github.com/hetznercloud/hcloud-python/issues/719 for more details.
    """

    _base_url = "/inference_models"

    def __init__(self, client: Client):
        super().__init__(client)
        self._client = client._client_hetzner

    def get_by_id(self, id: int) -> BoundInferenceModel:
        """
        Returns a specific Inference Model.

        See https://docs.hetzner.cloud/reference/hetzner#tag/inference-models/get_inference_model

        :param id: ID of the Inference Model.

        Experimental:
            Support for the Inference API is experimental, breaking changes may occur within minor releases.
            See https://github.com/hetznercloud/hcloud-python/issues/719 for more details.
        """
        response = self._client.request(
            method="GET",
            url=f"{self._base_url}/{id}",
        )
        return BoundInferenceModel(self, response["inference_model"])

    def get_by_name(self, name: str) -> BoundInferenceModel | None:
        """
        Returns a specific Inference Model.

        See https://docs.hetzner.cloud/reference/hetzner#tag/inference-models/list_inference_models

        :param name: Name of the Inference Model.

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
    ) -> InferenceModelsPageResult:
        """
        Returns a paginated list of Inference Models for a specific page.

        See https://docs.hetzner.cloud/reference/hetzner#tag/inference-models/list_inference_models

        :param name: Name of the Inference Model.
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
        return InferenceModelsPageResult(
            inference_models=[
                BoundInferenceModel(self, o) for o in response["inference_models"]
            ],
            meta=Meta.parse_meta(response),
        )

    def get_all(
        self,
        *,
        name: str | None = None,
    ) -> list[BoundInferenceModel]:
        """
        Returns all Inference Models.

        See https://docs.hetzner.cloud/reference/hetzner#tag/inference-models/list_inference_models

        :param name: Name of the Inference Model.

        Experimental:
            Support for the Inference API is experimental, breaking changes may occur within minor releases.
            See https://github.com/hetznercloud/hcloud-python/issues/719 for more details.
        """
        return self._iter_pages(
            self.get_list,
            name=name,
        )
