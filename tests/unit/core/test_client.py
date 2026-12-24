from __future__ import annotations

import copy
from typing import Any, NamedTuple
from unittest import mock

import pytest

from hcloud.actions import ActionsPageResult
from hcloud.core import BaseDomain, BoundModelBase, Meta, ResourceClientBase


class TestBoundModelBase:
    @pytest.fixture()
    def bound_model_class(self):
        class Model(BaseDomain):
            __api_properties__ = ("id", "name", "description")
            __slots__ = __api_properties__

            def __init__(self, id, name="", description=""):
                self.id = id
                self.name = name
                self.description = description

        class BoundModel(BoundModelBase, Model):
            model = Model

        return BoundModel

    @pytest.fixture()
    def client(self):
        client = mock.MagicMock()
        return client

    def test_get_exists_model_attribute_complete_model(self, bound_model_class, client):
        bound_model = bound_model_class(
            client=client,
            data={"id": 1, "name": "name", "description": "my_description"},
        )
        description = bound_model.description
        client.get_by_id.assert_not_called()
        assert description == "my_description"

    def test_get_non_exists_model_attribute_complete_model(
        self, bound_model_class, client
    ):
        bound_model = bound_model_class(
            client=client, data={"id": 1, "name": "name", "description": "description"}
        )
        with pytest.raises(AttributeError):
            _ = bound_model.content
        client.get_by_id.assert_not_called()

    def test_get_exists_model_attribute_incomplete_model(
        self, bound_model_class, client
    ):
        bound_model = bound_model_class(client=client, data={"id": 101}, complete=False)
        client.get_by_id.return_value = bound_model_class(
            client=client,
            data={"id": 101, "name": "name", "description": "super_description"},
        )
        description = bound_model.description
        client.get_by_id.assert_called_once_with(101)
        assert description == "super_description"
        assert bound_model.complete is True

    def test_get_filled_model_attribute_incomplete_model(
        self, bound_model_class, client
    ):
        bound_model = bound_model_class(client=client, data={"id": 101}, complete=False)
        id = bound_model.id
        client.get_by_id.assert_not_called()
        assert id == 101
        assert bound_model.complete is False

    def test_get_non_exists_model_attribute_incomplete_model(
        self, bound_model_class, client
    ):
        bound_model = bound_model_class(client=client, data={"id": 1}, complete=False)
        with pytest.raises(AttributeError):
            _ = bound_model.content
        client.get_by_id.assert_not_called()
        assert bound_model.complete is False

    def test_equality(self, bound_model_class, client):
        data = {"id": 1, "name": "name", "description": "my_description"}
        bound_model_a = bound_model_class(client=client, data=data)
        bound_model_b = bound_model_class(client=client, data=data)

        # Comparing a bound model with a base domain
        assert bound_model_a == bound_model_a.data_model

        # Identical bound models
        assert bound_model_a == bound_model_b
        assert bound_model_a == bound_model_b.data_model

        # Differing bound models
        bound_model_b.data_model.name = "changed_name"
        assert bound_model_a != bound_model_b
        assert bound_model_a != bound_model_b.data_model

    def test_copy(self, bound_model_class, client):
        bound_model = bound_model_class(
            client=client,
            data={"id": 1, "name": "name", "description": "my_description"},
        )

        result = copy.copy(bound_model)

        assert result is not bound_model
        assert type(result) is type(bound_model)
        assert result == bound_model
        assert result.complete is True
        assert result._client is client
        assert result.data_model is bound_model.data_model
        client.get_by_id.assert_not_called()

    def test_deepcopy(self, bound_model_class, client):
        bound_model = bound_model_class(
            client=client,
            data={"id": 1, "name": "name", "description": "my_description"},
        )

        result = copy.deepcopy({"key": [bound_model, bound_model]})["key"]

        assert result[0] is not bound_model
        assert result[0] is result[1]
        assert type(result[0]) is type(bound_model)
        assert result[0] == bound_model
        assert result[0].complete is True
        assert result[0]._client is client
        assert result[0].data_model is not bound_model.data_model
        client.get_by_id.assert_not_called()

        # The copy has its own data model
        result[0].data_model.name = "changed_name"
        assert result[0].name == "changed_name"
        assert bound_model.name == "name"

    @pytest.mark.parametrize("copy_func", [copy.copy, copy.deepcopy])
    def test_copy_incomplete_model(self, bound_model_class, client, copy_func):
        bound_model = bound_model_class(client=client, data={"id": 101}, complete=False)

        result = copy_func(bound_model)

        # Copying must not fetch the model from the API
        client.get_by_id.assert_not_called()
        assert result.complete is False
        assert bound_model.complete is False
        assert result.id == 101

        # The copy still fetches the missing properties on first access
        client.get_by_id.return_value = bound_model_class(
            client=client,
            data={"id": 101, "name": "name", "description": "super_description"},
        )
        assert result.description == "super_description"
        client.get_by_id.assert_called_once_with(101)
        assert result.complete is True
        assert bound_model.complete is False

    def test_get_attribute_without_data_model(self, bound_model_class):
        # The object exists without its data model while it is being rebuilt
        # without calling __init__ (e.g. by the copy or pickle modules).
        bound_model = bound_model_class.__new__(bound_model_class)

        with pytest.raises(AttributeError):
            _ = bound_model.data_model
        with pytest.raises(AttributeError):
            _ = bound_model.description
        assert not hasattr(bound_model, "__setstate__")


class TestResourceClientBase:
    @pytest.fixture()
    def client_class_constructor(self):
        def constructor(json_content_function):
            class CandiesPageResult(NamedTuple):
                candies: list[Any]
                meta: Meta

            class CandiesClient(ResourceClientBase):
                def get_list(self, status=None, page=None, per_page=None):
                    json_content = json_content_function(page)
                    results = [
                        (r, page, status, per_page) for r in json_content["candies"]
                    ]
                    return CandiesPageResult(results, Meta.parse_meta(json_content))

            return CandiesClient(mock.MagicMock())

        return constructor

    @pytest.fixture()
    def client_class_with_actions_constructor(self):
        def constructor(json_content_function):
            class CandiesClient(ResourceClientBase):
                def get_actions_list(self, status, page=None, per_page=None):
                    json_content = json_content_function(page)
                    results = [
                        (r, page, status, per_page) for r in json_content["actions"]
                    ]
                    return ActionsPageResult(results, Meta.parse_meta(json_content))

            return CandiesClient(mock.MagicMock())

        return constructor

    def test_iter_pages_no_meta(self, client_class_constructor):
        json_content = {"candies": [1, 2]}

        def json_content_function(_):
            return json_content

        candies_client = client_class_constructor(json_content_function)

        result = candies_client._iter_pages(candies_client.get_list, status="sweet")

        assert result == [(1, 1, "sweet", 50), (2, 1, "sweet", 50)]

    def test_iter_pages_no_next_page(self, client_class_constructor):
        json_content = {
            "candies": [1, 2],
            "meta": {"pagination": {"page": 1, "per_page": 11, "next_page": None}},
        }

        def json_content_function(_):
            return json_content

        candies_client = client_class_constructor(json_content_function)

        result = candies_client._iter_pages(candies_client.get_list, status="sweet")

        assert result == [(1, 1, "sweet", 50), (2, 1, "sweet", 50)]

    def test_iter_pages_ok(self, client_class_constructor):
        def json_content_function(p):
            return {
                "candies": [10 + p, 20 + p],
                "meta": {
                    "pagination": {
                        "page": p,
                        "per_page": 11,
                        "next_page": p + 1 if p < 3 else None,
                    }
                },
            }

        candies_client = client_class_constructor(json_content_function)

        result = candies_client._iter_pages(candies_client.get_list, status="sweet")

        assert result == [
            (11, 1, "sweet", 50),
            (21, 1, "sweet", 50),
            (12, 2, "sweet", 50),
            (22, 2, "sweet", 50),
            (13, 3, "sweet", 50),
            (23, 3, "sweet", 50),
        ]

    def test_get_actions_ok(self, client_class_with_actions_constructor):
        def json_content_function(p):
            return {
                "actions": [10 + p, 20 + p],
                "meta": {
                    "pagination": {
                        "page": p,
                        "per_page": 11,
                        "next_page": p + 1 if p < 3 else None,
                    }
                },
            }

        candies_client = client_class_with_actions_constructor(json_content_function)

        result = candies_client._iter_pages(
            candies_client.get_actions_list, status="sweet"
        )

        assert result == [
            (11, 1, "sweet", 50),
            (21, 1, "sweet", 50),
            (12, 2, "sweet", 50),
            (22, 2, "sweet", 50),
            (13, 3, "sweet", 50),
            (23, 3, "sweet", 50),
        ]

    def test_get_first_by_result_exists(self, client_class_constructor):
        json_content = {"candies": [1]}

        def json_content_function(_):
            return json_content

        candies_client = client_class_constructor(json_content_function)

        result = candies_client._get_first_by(candies_client.get_list, status="sweet")

        assert result == (1, None, "sweet", None)

    def test_get_first_by_result_does_not_exist(self, client_class_constructor):
        json_content = {"candies": []}

        def json_content_function(_):
            return json_content

        candies_client = client_class_constructor(json_content_function)

        result = candies_client._get_first_by(candies_client.get_list, status="sweet")

        assert result is None
