# pylint: disable=protected-access

from __future__ import annotations

from unittest import mock

import pytest
from dateutil.parser import isoparse

from hcloud import Client
from hcloud.inference_token_types import BoundInferenceTokenType, InferenceTokenType
from hcloud.inference_tokens import (
    BoundInferenceToken,
    InferenceToken,
    InferenceTokenCostCap,
    InferenceTokenModel,
    InferenceTokenModelUsage,
    InferenceTokenModelUsages,
    InferenceTokenModelUsageUnits,
    InferenceTokensClient,
)
from hcloud.prices import Price

from ..conftest import BoundModelTestCase


def assert_bound_inference_token1(
    o: BoundInferenceToken,
    resource_client: InferenceTokensClient,
):
    assert isinstance(o, BoundInferenceToken)
    assert o._client is resource_client
    assert o.id == 42
    assert o.name == "inference-token1"


def assert_bound_inference_token2(
    o: BoundInferenceToken,
    resource_client: InferenceTokensClient,
):
    assert isinstance(o, BoundInferenceToken)
    assert o._client is resource_client
    assert o.id == 43
    assert o.name == "inference-token2"


class TestBoundInferenceToken(BoundModelTestCase):
    methods = [
        BoundInferenceToken.update,
        BoundInferenceToken.delete,
        BoundInferenceToken.get_model_list,
        BoundInferenceToken.get_model_all,
    ]

    @pytest.fixture()
    def resource_client(self, client: Client) -> InferenceTokensClient:
        return client.inference_tokens

    @pytest.fixture()
    def bound_model(
        self,
        resource_client: InferenceTokensClient,
        inference_token1,
    ) -> BoundInferenceToken:
        return BoundInferenceToken(resource_client, data=inference_token1)

    def test_init(self, bound_model: BoundInferenceToken, resource_client):
        o = bound_model

        assert_bound_inference_token1(o, resource_client)

        assert o.labels == {"key": "value"}
        assert isinstance(o.inference_token_type, BoundInferenceTokenType)
        assert o.inference_token_type.id == 1
        assert o.inference_token_type.name == "usgb"
        assert o.inference_token_type.kind == "usage_based"
        assert o.key_prefix == "hit_a1b2c3d4"
        assert o.cost_cap == InferenceTokenCostCap(net="100.0000")
        assert o.usage == Price(net="4.0000", gross="4.7600")
        assert o.created == isoparse("2026-09-14T08:12:33Z")


class TestClient:
    @pytest.fixture()
    def resource_client(self, client: Client) -> InferenceTokensClient:
        return client.inference_tokens

    def test_get_by_id(
        self,
        request_mock: mock.MagicMock,
        resource_client: InferenceTokensClient,
        inference_token1,
    ):
        request_mock.return_value = {"inference_token": inference_token1}

        result = resource_client.get_by_id(42)

        request_mock.assert_called_with(
            method="GET",
            url="/inference_tokens/42",
        )

        assert_bound_inference_token1(result, resource_client)

    @pytest.mark.parametrize(
        "params",
        [
            ({"name": "inference-token1"}),
            ({"label_selector": "key=value"}),
            ({"inference_token_type": InferenceTokenType(name="usgb")}),
            ({"inference_token_type": InferenceTokenType(id=1)}),
            ({"sort": ["id:asc"]}),
            ({"page": 1, "per_page": 10}),
            ({}),
        ],
    )
    def test_get_list(
        self,
        request_mock: mock.MagicMock,
        resource_client: InferenceTokensClient,
        inference_token1,
        inference_token2,
        params,
    ):
        request_mock.return_value = {
            "inference_tokens": [inference_token1, inference_token2]
        }

        result = resource_client.get_list(**params)

        if "inference_token_type" in params:
            params["inference_token_type"] = params["inference_token_type"].id_or_name

        request_mock.assert_called_with(
            method="GET",
            url="/inference_tokens",
            params=params,
        )

        assert result.meta is not None
        assert len(result.inference_tokens) == 2

        assert_bound_inference_token1(result.inference_tokens[0], resource_client)
        assert_bound_inference_token2(result.inference_tokens[1], resource_client)

    @pytest.mark.parametrize(
        "params",
        [
            {"name": "inference-token1"},
            {"label_selector": "key=value"},
            {"inference_token_type": InferenceTokenType(name="usgb")},
            {"sort": ["id:asc"]},
            {},
        ],
    )
    def test_get_all(
        self,
        request_mock: mock.MagicMock,
        resource_client: InferenceTokensClient,
        inference_token1,
        inference_token2,
        params,
    ):
        request_mock.return_value = {
            "inference_tokens": [inference_token1, inference_token2]
        }

        result = resource_client.get_all(**params)

        if "inference_token_type" in params:
            params["inference_token_type"] = params["inference_token_type"].id_or_name

        request_mock.assert_called_with(
            url="/inference_tokens",
            method="GET",
            params={**params, "page": 1, "per_page": 50},
        )

        assert len(result) == 2

        assert_bound_inference_token1(result[0], resource_client)
        assert_bound_inference_token2(result[1], resource_client)

    def test_get_by_name(
        self,
        request_mock: mock.MagicMock,
        resource_client: InferenceTokensClient,
        inference_token1,
    ):
        request_mock.return_value = {"inference_tokens": [inference_token1]}

        result = resource_client.get_by_name("inference-token1")

        request_mock.assert_called_with(
            method="GET",
            url="/inference_tokens",
            params={"name": "inference-token1"},
        )

        assert_bound_inference_token1(result, resource_client)

    def test_create(
        self,
        request_mock: mock.MagicMock,
        resource_client: InferenceTokensClient,
        inference_token1,
    ):
        request_mock.return_value = {
            "inference_token": inference_token1,
            "key": "hit_a1b2c3d4e5f6g7h8i9j0",
        }

        result = resource_client.create(
            name="inference-token1",
            inference_token_type=InferenceTokenType(name="usgb"),
            cost_cap=InferenceTokenCostCap(net="100.00"),
            labels={"key": "value"},
        )

        request_mock.assert_called_with(
            method="POST",
            url="/inference_tokens",
            json={
                "name": "inference-token1",
                "inference_token_type": "usgb",
                "cost_cap": {"net": "100.00"},
                "labels": {"key": "value"},
            },
        )

        assert_bound_inference_token1(result.inference_token, resource_client)
        assert result.key == "hit_a1b2c3d4e5f6g7h8i9j0"

    def test_create_minimal(
        self,
        request_mock: mock.MagicMock,
        resource_client: InferenceTokensClient,
        inference_token1,
    ):
        request_mock.return_value = {
            "inference_token": inference_token1,
            "key": "hit_a1b2c3d4e5f6g7h8i9j0",
        }

        result = resource_client.create(
            name="inference-token1",
            inference_token_type=InferenceTokenType(id=1),
        )

        request_mock.assert_called_with(
            method="POST",
            url="/inference_tokens",
            json={
                "name": "inference-token1",
                "inference_token_type": 1,
            },
        )

        assert_bound_inference_token1(result.inference_token, resource_client)
        assert result.key == "hit_a1b2c3d4e5f6g7h8i9j0"

    def test_update(
        self,
        request_mock: mock.MagicMock,
        resource_client: InferenceTokensClient,
        inference_token1,
    ):
        request_mock.return_value = {
            "inference_token": inference_token1,
        }

        result = resource_client.update(
            InferenceToken(id=42),
            name="name",
            labels={"key": "value"},
            cost_cap=InferenceTokenCostCap(net="50.00"),
        )

        request_mock.assert_called_with(
            method="PUT",
            url="/inference_tokens/42",
            json={
                "name": "name",
                "labels": {"key": "value"},
                "cost_cap": {"net": "50.00"},
            },
        )

        assert_bound_inference_token1(result, resource_client)

    def test_update_minimal(
        self,
        request_mock: mock.MagicMock,
        resource_client: InferenceTokensClient,
        inference_token1,
    ):
        request_mock.return_value = {
            "inference_token": inference_token1,
        }

        result = resource_client.update(InferenceToken(id=42))

        request_mock.assert_called_with(
            method="PUT",
            url="/inference_tokens/42",
            json={},
        )

        assert_bound_inference_token1(result, resource_client)

    def test_delete(
        self,
        request_mock: mock.MagicMock,
        resource_client: InferenceTokensClient,
    ):
        request_mock.return_value = {}

        result = resource_client.delete(InferenceToken(id=42))

        request_mock.assert_called_with(
            method="DELETE",
            url="/inference_tokens/42",
        )

        assert result is None

    @pytest.mark.parametrize(
        "params",
        [
            {"page": 1, "per_page": 10},
            {},
        ],
    )
    def test_get_model_list(
        self,
        request_mock: mock.MagicMock,
        resource_client: InferenceTokensClient,
        inference_token_model1,
        inference_token_model2,
        params,
    ):
        request_mock.return_value = {
            "models": [inference_token_model1, inference_token_model2],
        }

        result = resource_client.get_model_list(InferenceToken(id=42), **params)

        request_mock.assert_called_with(
            method="GET",
            url="/inference_tokens/42/models",
            params=params,
        )

        assert result.meta is not None
        assert len(result.models) == 2

        result1 = result.models[0]
        result2 = result.models[1]

        assert isinstance(result1, InferenceTokenModel)
        assert result1.id == 7
        assert result1.name == "Qwen/Qwen3.8-27B"
        assert result1.description == "Qwen3.8 27B"
        assert result1.category == "public"
        assert result1.quantization == "BF16"
        assert result1.parameter_size == "27B"
        assert result1.context_size == 32768
        assert result1.tasks == ["chat", "code", "tool_calling"]
        assert result1.deprecation is None
        assert isinstance(result1.inference_token, BoundInferenceToken)
        assert result1.inference_token._client is resource_client
        assert result1.inference_token.id == 42
        assert result1.request_limit == 100
        assert isinstance(result1.usages, InferenceTokenModelUsages)
        assert isinstance(result1.usages.unbatched, InferenceTokenModelUsageUnits)
        assert result1.usages.unbatched.input == InferenceTokenModelUsage(
            amount="12400000.000",
            usage={"net": "3.1000", "gross": "3.6890"},
        )
        assert result1.usages.unbatched.input.usage == Price(
            net="3.1000", gross="3.6890"
        )
        assert result1.usages.unbatched.cached == InferenceTokenModelUsage(
            amount="800000.000",
            usage={"net": "0.0400", "gross": "0.0476"},
        )
        assert result1.usages.unbatched.output == InferenceTokenModelUsage(
            amount="3100000.000",
            usage={"net": "1.8600", "gross": "2.2134"},
        )
        assert result1.usages.unbatched.hours is None
        assert isinstance(result1.usages.batched, InferenceTokenModelUsageUnits)
        assert result1.usages.batched.input is None
        assert result1.usages.batched.cached is None
        assert result1.usages.batched.output is None
        assert result1.usages.batched.hours is None

        assert result2.id == 8
        assert result2.name == "openai/whisper-large-v3"
        assert result2.description == "whisper large-v3"
        assert result2.quantization is None
        assert result2.tasks is None
        assert result2.deprecation.announced == isoparse("2026-09-01T00:00:00+00:00")
        assert result2.deprecation.unavailable_after == isoparse(
            "2026-12-01T00:00:00+00:00"
        )
        assert result2.request_limit == 10
        assert result2.usages.unbatched.input is None
        assert result2.usages.unbatched.hours == InferenceTokenModelUsage(
            amount="3600.000",
            usage={"net": "0.1000", "gross": "0.1190"},
        )

    def test_get_model_all(
        self,
        request_mock: mock.MagicMock,
        resource_client: InferenceTokensClient,
        inference_token_model1,
        inference_token_model2,
    ):
        request_mock.return_value = {
            "models": [inference_token_model1, inference_token_model2],
        }

        result = resource_client.get_model_all(InferenceToken(id=42))

        request_mock.assert_called_with(
            method="GET",
            url="/inference_tokens/42/models",
            params={"page": 1, "per_page": 50},
        )

        assert len(result) == 2
        assert result[0].id == 7
        assert result[1].id == 8
