# pylint: disable=protected-access

from __future__ import annotations

from unittest import mock

import pytest
from dateutil.parser import isoparse

from hcloud import Client
from hcloud.inference_token_types import (
    BoundInferenceTokenType,
    InferenceTokenTypePrices,
    InferenceTokenTypesClient,
)
from hcloud.prices import Price

from ..conftest import BoundModelTestCase


def assert_bound_model1(
    o: BoundInferenceTokenType,
    client: InferenceTokenTypesClient,
):
    assert isinstance(o, BoundInferenceTokenType)
    assert o._client is client
    assert o.id == 1
    assert o.name == "usgb"


def assert_bound_model2(
    o: BoundInferenceTokenType,
    client: InferenceTokenTypesClient,
):
    assert isinstance(o, BoundInferenceTokenType)
    assert o._client is client
    assert o.id == 2
    assert o.name == "subs"


class TestBoundInferenceTokenType(BoundModelTestCase):
    methods = []

    @pytest.fixture()
    def resource_client(self, client: Client) -> InferenceTokenTypesClient:
        return client.inference_token_types

    @pytest.fixture()
    def bound_model(
        self,
        resource_client: InferenceTokenTypesClient,
        inference_token_type1,
    ) -> BoundInferenceTokenType:
        return BoundInferenceTokenType(resource_client, data=inference_token_type1)

    def test_init(
        self,
        bound_model: BoundInferenceTokenType,
        resource_client: InferenceTokenTypesClient,
    ):
        o = bound_model

        assert_bound_model1(o, resource_client)

        assert o.kind == "usage_based"
        assert o.description == "Usage-based"
        assert o.available is True
        assert o.deprecation.announced == isoparse("2026-09-01T00:00:00+00:00")
        assert o.deprecation.unavailable_after == isoparse("2026-12-01T00:00:00+00:00")
        assert isinstance(o.prices, InferenceTokenTypePrices)
        assert isinstance(o.prices.hourly, Price)
        assert o.prices.hourly.net == "0.0000"
        assert o.prices.hourly.gross == "0.0000"
        assert isinstance(o.prices.monthly, Price)
        assert o.prices.monthly.net == "0.0000"
        assert o.prices.monthly.gross == "0.0000"

    def test_init_minimal(self, resource_client: InferenceTokenTypesClient):
        o = BoundInferenceTokenType(resource_client, data={"id": 1})
        assert o.id == 1


class TestClient:
    @pytest.fixture()
    def resource_client(self, client: Client) -> InferenceTokenTypesClient:
        return client.inference_token_types

    def test_get_by_id(
        self,
        request_mock: mock.MagicMock,
        resource_client: InferenceTokenTypesClient,
        inference_token_type1,
    ):
        request_mock.return_value = {"inference_token_type": inference_token_type1}

        result = resource_client.get_by_id(1)

        request_mock.assert_called_with(
            method="GET",
            url="/inference_token_types/1",
        )

        assert_bound_model1(result, resource_client)

    @pytest.mark.parametrize(
        "params",
        [
            {"name": "usgb", "page": 1, "per_page": 10},
            {},
        ],
    )
    def test_get_list(
        self,
        request_mock: mock.MagicMock,
        resource_client: InferenceTokenTypesClient,
        inference_token_type1,
        inference_token_type2,
        params,
    ):
        request_mock.return_value = {
            "inference_token_types": [inference_token_type1, inference_token_type2]
        }

        result = resource_client.get_list(**params)

        request_mock.assert_called_with(
            url="/inference_token_types",
            method="GET",
            params=params,
        )

        assert result.meta is not None
        assert len(result.inference_token_types) == 2

        assert_bound_model1(result.inference_token_types[0], resource_client)
        assert_bound_model2(result.inference_token_types[1], resource_client)

    @pytest.mark.parametrize(
        "params",
        [
            {"name": "usgb"},
            {},
        ],
    )
    def test_get_all(
        self,
        request_mock: mock.MagicMock,
        resource_client: InferenceTokenTypesClient,
        inference_token_type1,
        inference_token_type2,
        params,
    ):
        request_mock.return_value = {
            "inference_token_types": [inference_token_type1, inference_token_type2]
        }

        result = resource_client.get_all(**params)

        request_mock.assert_called_with(
            url="/inference_token_types",
            method="GET",
            params={**params, "page": 1, "per_page": 50},
        )

        assert len(result) == 2
        assert_bound_model1(result[0], resource_client)
        assert_bound_model2(result[1], resource_client)

    def test_get_by_name(
        self,
        request_mock: mock.MagicMock,
        resource_client: InferenceTokenTypesClient,
        inference_token_type1,
    ):
        request_mock.return_value = {"inference_token_types": [inference_token_type1]}

        result = resource_client.get_by_name("usgb")

        request_mock.assert_called_with(
            method="GET",
            url="/inference_token_types",
            params={"name": "usgb"},
        )

        assert_bound_model1(result, resource_client)
