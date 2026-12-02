# pylint: disable=protected-access

from __future__ import annotations

from unittest import mock

import pytest
from dateutil.parser import isoparse

from hcloud import Client
from hcloud.inference_models import (
    BoundInferenceModel,
    InferenceModelPrices,
    InferenceModelPricesUnits,
    InferenceModelsClient,
)
from hcloud.prices import Price


def assert_bound_model1(
    o: BoundInferenceModel,
    client: InferenceModelsClient,
):
    assert isinstance(o, BoundInferenceModel)
    assert o._client is client
    assert o.id == 7
    assert o.name == "Qwen/Qwen3.8-27B"


def assert_bound_model2(
    o: BoundInferenceModel,
    client: InferenceModelsClient,
):
    assert isinstance(o, BoundInferenceModel)
    assert o._client is client
    assert o.id == 8
    assert o.name == "openai/whisper-large-v3"


class TestBoundInferenceModel:
    @pytest.fixture()
    def resource_client(self, client: Client) -> InferenceModelsClient:
        return client.inference_models

    @pytest.fixture()
    def bound_model(
        self,
        resource_client: InferenceModelsClient,
        inference_model1,
    ) -> BoundInferenceModel:
        return BoundInferenceModel(resource_client, data=inference_model1)

    def test_init(
        self,
        bound_model: BoundInferenceModel,
        resource_client: InferenceModelsClient,
    ):
        o = bound_model

        assert_bound_model1(o, resource_client)

        assert o.description == "Qwen3.8 27B"
        assert o.category == "public"
        assert o.quantization == "BF16"
        assert o.parameter_size == "27B"
        assert o.context_size == 32768
        assert o.tasks == ["chat", "code", "tool_calling"]
        assert o.deprecation.announced == isoparse("2026-09-01T00:00:00Z")
        assert o.deprecation.unavailable_after == isoparse("2026-12-01T00:00:00Z")
        assert isinstance(o.prices, InferenceModelPrices)
        assert isinstance(o.prices.unbatched, InferenceModelPricesUnits)
        assert isinstance(o.prices.unbatched.input, Price)
        assert o.prices.unbatched.input.net == "0.2500"
        assert o.prices.unbatched.input.gross == "0.2975"
        assert isinstance(o.prices.unbatched.cached, Price)
        assert o.prices.unbatched.cached.net == "0.0500"
        assert o.prices.unbatched.cached.gross == "0.0595"
        assert isinstance(o.prices.unbatched.output, Price)
        assert o.prices.unbatched.output.net == "0.6000"
        assert o.prices.unbatched.output.gross == "0.7140"
        assert o.prices.unbatched.hours is None
        assert isinstance(o.prices.batched, InferenceModelPricesUnits)
        assert o.prices.batched.input is None
        assert o.prices.batched.cached is None
        assert o.prices.batched.output is None
        assert o.prices.batched.hours is None

    def test_init_minimal(self, resource_client: InferenceModelsClient):
        o = BoundInferenceModel(resource_client, data={"id": 7})
        assert o.id == 7


class TestClient:
    @pytest.fixture()
    def resource_client(self, client: Client) -> InferenceModelsClient:
        return client.inference_models

    def test_get_by_id(
        self,
        request_mock: mock.MagicMock,
        resource_client: InferenceModelsClient,
        inference_model1,
    ):
        request_mock.return_value = {"inference_model": inference_model1}

        result = resource_client.get_by_id(7)

        request_mock.assert_called_with(
            method="GET",
            url="/inference_models/7",
        )

        assert_bound_model1(result, resource_client)

    @pytest.mark.parametrize(
        "params",
        [
            {"name": "Qwen/Qwen3.8-27B", "page": 1, "per_page": 10},
            {},
        ],
    )
    def test_get_list(
        self,
        request_mock: mock.MagicMock,
        resource_client: InferenceModelsClient,
        inference_model1,
        inference_model2,
        params,
    ):
        request_mock.return_value = {
            "inference_models": [inference_model1, inference_model2]
        }

        result = resource_client.get_list(**params)

        request_mock.assert_called_with(
            method="GET",
            url="/inference_models",
            params=params,
        )

        assert result.meta is not None
        assert len(result.inference_models) == 2

        assert_bound_model1(result.inference_models[0], resource_client)
        assert_bound_model2(result.inference_models[1], resource_client)

    @pytest.mark.parametrize(
        "params",
        [
            {"name": "Qwen/Qwen3.8-27B"},
            {},
        ],
    )
    def test_get_all(
        self,
        request_mock: mock.MagicMock,
        resource_client: InferenceModelsClient,
        inference_model1,
        inference_model2,
        params,
    ):
        request_mock.return_value = {
            "inference_models": [inference_model1, inference_model2]
        }

        result = resource_client.get_all(**params)

        request_mock.assert_called_with(
            url="/inference_models",
            method="GET",
            params={**params, "page": 1, "per_page": 50},
        )

        assert len(result) == 2

        assert_bound_model1(result[0], resource_client)
        assert_bound_model2(result[1], resource_client)

    def test_get_by_name(
        self,
        request_mock: mock.MagicMock,
        resource_client: InferenceModelsClient,
        inference_model1,
    ):
        request_mock.return_value = {"inference_models": [inference_model1]}

        result = resource_client.get_by_name("Qwen/Qwen3.8-27B")

        request_mock.assert_called_with(
            method="GET",
            url="/inference_models",
            params={"name": "Qwen/Qwen3.8-27B"},
        )

        assert_bound_model1(result, resource_client)
