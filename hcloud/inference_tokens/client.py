from __future__ import annotations

from typing import TYPE_CHECKING, Any, NamedTuple

from ..core import BoundModelBase, Meta, ResourceClientBase
from ..inference_token_types import BoundInferenceTokenType, InferenceTokenType
from .domain import (
    CreateInferenceTokenResponse,
    InferenceToken,
    InferenceTokenCostCap,
    InferenceTokenModel,
)

if TYPE_CHECKING:
    from .._client import Client

__all__ = [
    "BoundInferenceToken",
    "InferenceTokensPageResult",
    "InferenceTokenModelsPageResult",
    "InferenceTokensClient",
]


class BoundInferenceToken(BoundModelBase[InferenceToken], InferenceToken):
    _client: InferenceTokensClient

    model = InferenceToken

    def __init__(
        self,
        client: InferenceTokensClient,
        data: dict[str, Any],
        complete: bool = True,
    ):
        raw = data.get("inference_token_type")
        if raw is not None:
            data["inference_token_type"] = BoundInferenceTokenType(
                client._parent.inference_token_types, raw
            )

        raw = data.get("cost_cap")
        if raw is not None:
            data["cost_cap"] = InferenceTokenCostCap.from_dict(raw)

        super().__init__(client, data, complete)

    def update(
        self,
        *,
        name: str | None = None,
        cost_cap: InferenceTokenCostCap | None = None,
        labels: dict[str, str] | None = None,
    ) -> BoundInferenceToken:
        """
        Updates the Inference Token.

        See https://docs.hetzner.cloud/reference/hetzner#tag/inference-tokens/update_inference_token

        :param name: Name of the Inference Token.
        :param labels: User-defined labels (key/value pairs) for the Inference Token.
        :param cost_cap: Monthly cost cap of the Inference Token without VAT, as a decimal string (e.g. ``"10.00"``).

        Experimental:
            Support for the Inference API is experimental, breaking changes may occur within minor releases.
            See https://github.com/hetznercloud/hcloud-python/issues/719 for more details.
        """
        return self._client.update(
            self,
            name=name,
            cost_cap=cost_cap,
            labels=labels,
        )

    def delete(self) -> None:
        """
        Deletes the Inference Token.

        See https://docs.hetzner.cloud/reference/hetzner#tag/inference-tokens/delete_inference_token

        Experimental:
            Support for the Inference API is experimental, breaking changes may occur within minor releases.
            See https://github.com/hetznercloud/hcloud-python/issues/719 for more details.
        """
        return self._client.delete(self)

    def get_model_list(
        self,
        *,
        page: int | None = None,
        per_page: int | None = None,
    ) -> InferenceTokenModelsPageResult:
        """
        Returns a paginated list of Inference Models for the Inference Token.

        See https://docs.hetzner.cloud/reference/hetzner#tag/inference-tokens/list_inference_token_models

        :param page: Page number to return.
        :param per_page: Maximum number of entries returned per page.

        Experimental:
            Support for the Inference API is experimental, breaking changes may occur within minor releases.
            See https://github.com/hetznercloud/hcloud-python/issues/719 for more details.
        """
        return self._client.get_model_list(
            self,
            page=page,
            per_page=per_page,
        )

    def get_model_all(self) -> list[InferenceTokenModel]:
        """
        Returns all Inference Models for the Inference Token.

        See https://docs.hetzner.cloud/reference/hetzner#tag/inference-tokens/list_inference_token_models

        Experimental:
            Support for the Inference API is experimental, breaking changes may occur within minor releases.
            See https://github.com/hetznercloud/hcloud-python/issues/719 for more details.
        """
        return self._client.get_model_all(self)


class InferenceTokensPageResult(NamedTuple):
    inference_tokens: list[BoundInferenceToken]
    meta: Meta


class InferenceTokenModelsPageResult(NamedTuple):
    models: list[InferenceTokenModel]
    meta: Meta


class InferenceTokensClient(ResourceClientBase):
    """
    A client for the Inference Tokens API.

    See https://docs.hetzner.cloud/reference/hetzner#tag/inference-tokens

    Experimental:
        Support for the Inference API is experimental, breaking changes may occur within minor releases.
        See https://github.com/hetznercloud/hcloud-python/issues/719 for more details.
    """

    _base_url = "/inference_tokens"

    def __init__(self, client: Client):
        super().__init__(client)
        self._client = client._client_hetzner

    def get_by_id(self, id: int) -> BoundInferenceToken:
        """
        Returns a specific Inference Token.

        See https://docs.hetzner.cloud/reference/hetzner#tag/inference-tokens/get_inference_token

        :param id: ID of the Inference Token.

        Experimental:
            Support for the Inference API is experimental, breaking changes may occur within minor releases.
            See https://github.com/hetznercloud/hcloud-python/issues/719 for more details.
        """
        response = self._client.request(
            method="GET",
            url=f"{self._base_url}/{id}",
        )
        return BoundInferenceToken(self, response["inference_token"])

    def get_by_name(self, name: str) -> BoundInferenceToken | None:
        """
        Returns a specific Inference Token.

        See https://docs.hetzner.cloud/reference/hetzner#tag/inference-tokens/list_inference_tokens

        :param name: Name of the Inference Token.

        Experimental:
            Support for the Inference API is experimental, breaking changes may occur within minor releases.
            See https://github.com/hetznercloud/hcloud-python/issues/719 for more details.
        """
        return self._get_first_by(self.get_list, name=name)

    def get_list(
        self,
        *,
        name: str | None = None,
        label_selector: str | None = None,
        inference_token_type: (
            BoundInferenceTokenType | InferenceTokenType | None
        ) = None,
        sort: list[str] | None = None,
        page: int | None = None,
        per_page: int | None = None,
    ) -> InferenceTokensPageResult:
        """
        Returns a paginated list of Inference Tokens for a specific page.

        See https://docs.hetzner.cloud/reference/hetzner#tag/inference-tokens/list_inference_tokens

        :param name: Name of the Inference Token.
        :param label_selector: Filter resources by labels. The response will only contain resources matching the label selector.
        :param inference_token_type: Filter resources by their Inference Token Type (ID or name).
        :param sort: Sort resources by field and direction.
        :param page: Page number to return.
        :param per_page: Maximum number of entries returned per page.

        Experimental:
            Support for the Inference API is experimental, breaking changes may occur within minor releases.
            See https://github.com/hetznercloud/hcloud-python/issues/719 for more details.
        """
        params: dict[str, Any] = {}
        if name is not None:
            params["name"] = name
        if label_selector is not None:
            params["label_selector"] = label_selector
        if inference_token_type is not None:
            params["inference_token_type"] = inference_token_type.id_or_name
        if sort is not None:
            params["sort"] = sort
        if page is not None:
            params["page"] = page
        if per_page is not None:
            params["per_page"] = per_page

        response = self._client.request(
            method="GET",
            url=f"{self._base_url}",
            params=params,
        )
        return InferenceTokensPageResult(
            inference_tokens=[
                BoundInferenceToken(self, o) for o in response["inference_tokens"]
            ],
            meta=Meta.parse_meta(response),
        )

    def get_all(
        self,
        *,
        name: str | None = None,
        label_selector: str | None = None,
        inference_token_type: (
            BoundInferenceTokenType | InferenceTokenType | None
        ) = None,
        sort: list[str] | None = None,
    ) -> list[BoundInferenceToken]:
        """
        Returns all Inference Tokens.

        See https://docs.hetzner.cloud/reference/hetzner#tag/inference-tokens/list_inference_tokens

        :param name: Name of the Inference Token.
        :param label_selector: Filter resources by labels. The response will only contain resources matching the label selector.
        :param inference_token_type: Filter resources by their Inference Token Type (ID or name).
        :param sort: Sort resources by field and direction.

        Experimental:
            Support for the Inference API is experimental, breaking changes may occur within minor releases.
            See https://github.com/hetznercloud/hcloud-python/issues/719 for more details.
        """
        return self._iter_pages(
            self.get_list,
            name=name,
            label_selector=label_selector,
            inference_token_type=inference_token_type,
            sort=sort,
        )

    def create(
        self,
        *,
        name: str,
        inference_token_type: BoundInferenceTokenType | InferenceTokenType,
        cost_cap: InferenceTokenCostCap | None = None,
        labels: dict[str, str] | None = None,
    ) -> CreateInferenceTokenResponse:
        """
        Creates an Inference Token.

        The response contains the key of the Inference Token. It is only returned once
        and cannot be retrieved again.

        See https://docs.hetzner.cloud/reference/hetzner#tag/inference-tokens/create_inference_token

        :param name: Name of the Inference Token.
        :param inference_token_type: Type of the Inference Token.
        :param cost_cap: Monthly cost cap of the Inference Token without VAT, as a decimal string (e.g. ``"10.00"``).
        :param labels: User-defined labels (key/value pairs) for the Inference Token.

        Experimental:
            Support for the Inference API is experimental, breaking changes may occur within minor releases.
            See https://github.com/hetznercloud/hcloud-python/issues/719 for more details.
        """
        data: dict[str, Any] = {
            "name": name,
            "inference_token_type": inference_token_type.id_or_name,
        }
        if cost_cap is not None:
            data["cost_cap"] = {"net": cost_cap.net}
        if labels is not None:
            data["labels"] = labels

        response = self._client.request(
            method="POST",
            url=f"{self._base_url}",
            json=data,
        )

        return CreateInferenceTokenResponse(
            inference_token=BoundInferenceToken(self, response["inference_token"]),
            key=response["key"],
        )

    def update(
        self,
        inference_token: BoundInferenceToken | InferenceToken,
        *,
        name: str | None = None,
        cost_cap: InferenceTokenCostCap | None = None,
        labels: dict[str, str] | None = None,
    ) -> BoundInferenceToken:
        """
        Updates an Inference Token.

        See https://docs.hetzner.cloud/reference/hetzner#tag/inference-tokens/update_inference_token

        :param inference_token: Inference Token to update.
        :param name: Name of the Inference Token.
        :param labels: User-defined labels (key/value pairs) for the Inference Token.
        :param cost_cap: Monthly cost cap of the Inference Token without VAT, as a decimal string (e.g. ``"10.00"``).

        Experimental:
            Support for the Inference API is experimental, breaking changes may occur within minor releases.
            See https://github.com/hetznercloud/hcloud-python/issues/719 for more details.
        """
        data: dict[str, Any] = {}
        if name is not None:
            data["name"] = name
        if labels is not None:
            data["labels"] = labels
        if cost_cap is not None:
            data["cost_cap"] = {"net": cost_cap.net}

        response = self._client.request(
            method="PUT",
            url=f"{self._base_url}/{inference_token.id}",
            json=data,
        )

        return BoundInferenceToken(self, response["inference_token"])

    def delete(
        self,
        inference_token: BoundInferenceToken | InferenceToken,
    ) -> None:
        """
        Deletes an Inference Token.

        See https://docs.hetzner.cloud/reference/hetzner#tag/inference-tokens/delete_inference_token

        :param inference_token: Inference Token to delete.

        Experimental:
            Support for the Inference API is experimental, breaking changes may occur within minor releases.
            See https://github.com/hetznercloud/hcloud-python/issues/719 for more details.
        """
        self._client.request(
            method="DELETE",
            url=f"{self._base_url}/{inference_token.id}",
        )

    def get_model_list(
        self,
        inference_token: BoundInferenceToken | InferenceToken,
        *,
        page: int | None = None,
        per_page: int | None = None,
    ) -> InferenceTokenModelsPageResult:
        """
        Returns a paginated list of Inference Models for an Inference Token.

        See https://docs.hetzner.cloud/reference/hetzner#tag/inference-tokens/list_inference_token_models

        :param inference_token: Inference Token to get the Inference Models from.
        :param page: Page number to return.
        :param per_page: Maximum number of entries returned per page.

        Experimental:
            Support for the Inference API is experimental, breaking changes may occur within minor releases.
            See https://github.com/hetznercloud/hcloud-python/issues/719 for more details.
        """
        params: dict[str, Any] = {}
        if page is not None:
            params["page"] = page
        if per_page is not None:
            params["per_page"] = per_page

        response = self._client.request(
            method="GET",
            url=f"{self._base_url}/{inference_token.id}/models",
            params=params,
        )

        models = []
        for o in response["models"]:
            o["inference_token"] = BoundInferenceToken(
                self, data={"id": o["inference_token"]}, complete=False
            )
            models.append(InferenceTokenModel.from_dict(o))

        return InferenceTokenModelsPageResult(
            models=models,
            meta=Meta.parse_meta(response),
        )

    def get_model_all(
        self,
        inference_token: BoundInferenceToken | InferenceToken,
    ) -> list[InferenceTokenModel]:
        """
        Returns all Inference Models for an Inference Token.

        See https://docs.hetzner.cloud/reference/hetzner#tag/inference-tokens/list_inference_token_models

        :param inference_token: Inference Token to get the Inference Models from.

        Experimental:
            Support for the Inference API is experimental, breaking changes may occur within minor releases.
            See https://github.com/hetznercloud/hcloud-python/issues/719 for more details.
        """
        return self._iter_pages(
            self.get_model_list,
            inference_token,
        )
