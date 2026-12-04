import json
import uuid
from typing import ClassVar
from unittest.mock import MagicMock, patch

import pytest
from django.core.cache import caches
from django.core.cache.backends.locmem import LocMemCache
from model_bakery.baker import prepare_recipe
from registration.models.activity import Activity
from reporting.models import ActivityJsonSchema
from reporting.models.configuration import Configuration
from reporting.models.source_type import SourceType
from reporting.service.form_builder_service import (
    build_schema,
    build_source_type_schema,
    handle_gas_types,
    handle_source_type_schema,
)

pytestmark = pytest.mark.django_db


class TestHandleSourceTypeMethod:
    gas_type_enum: ClassVar[list[str]] = ["CAS", "GGIRCS"]
    gas_type_one_of: ClassVar[dict[str, str]] = {"gas_type": "one_of"}

    def test_handle_source_type_schema_with_both_unit_and_fuel(self):
        json_schema = {
            "properties": {
                "units": {
                    "items": {
                        "properties": {
                            "fuels": {
                                "items": {
                                    "properties": {
                                        "fuelType": {
                                            "properties": {"fuelName": {"enum": []}}
                                        },
                                        "emissions": {
                                            "items": {
                                                "properties": {"gasType": {"enum": []}},
                                                "dependencies": {},
                                            },
                                        },
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
        source_type_schema = prepare_recipe(
            "reporting.tests.utils.activity_source_type_json_schema",
            json_schema=json_schema,
            has_unit=True,
            has_fuel=True,
        )

        returned_schema = handle_source_type_schema(
            source_type_schema, self.gas_type_enum, self.gas_type_one_of
        )

        assert (
            len(
                returned_schema["properties"]["units"]["items"]["properties"]["fuels"][
                    "items"
                ]["properties"]["fuelType"]["properties"]["fuelName"]["enum"]
            )
            > 0
        )
        assert (
            returned_schema["properties"]["units"]["items"]["properties"]["fuels"][
                "items"
            ]["properties"]["emissions"]["items"]["properties"]["gasType"]["enum"]
            == self.gas_type_enum
        )
        assert (
            returned_schema["properties"]["units"]["items"]["properties"]["fuels"][
                "items"
            ]["properties"]["emissions"]["items"]["dependencies"]
            == self.gas_type_one_of
        )

    def test_handle_source_type_schema_with_unit_and_no_fuel(self):
        json_schema = {
            "properties": {
                "units": {
                    "items": {
                        "properties": {
                            "emissions": {
                                "items": {
                                    "properties": {"gasType": {"enum": []}},
                                    "dependencies": {},
                                },
                            },
                        },
                    }
                }
            }
        }

        source_type_schema = prepare_recipe(
            "reporting.tests.utils.activity_source_type_json_schema",
            json_schema=json_schema,
            has_unit=True,
            has_fuel=False,
        )

        returned_schema = handle_source_type_schema(
            source_type_schema, self.gas_type_enum, self.gas_type_one_of
        )

        assert (
            returned_schema["properties"]["units"]["items"]["properties"]["emissions"][
                "items"
            ]["properties"]["gasType"]["enum"]
            == self.gas_type_enum
        )
        assert (
            returned_schema["properties"]["units"]["items"]["properties"]["emissions"][
                "items"
            ]["dependencies"]
            == self.gas_type_one_of
        )

    def test_handle_source_type_schema_with_fuel_and_no_unit(self):
        json_schema = {
            "properties": {
                "fuels": {
                    "items": {
                        "properties": {
                            "fuelType": {"properties": {"fuelName": {"enum": []}}},
                            "emissions": {
                                "items": {
                                    "properties": {"gasType": {"enum": []}},
                                    "dependencies": {},
                                },
                            },
                        }
                    }
                }
            }
        }
        source_type_schema = prepare_recipe(
            "reporting.tests.utils.activity_source_type_json_schema",
            json_schema=json_schema,
            has_unit=False,
            has_fuel=True,
        )

        returned_schema = handle_source_type_schema(
            source_type_schema, self.gas_type_enum, self.gas_type_one_of
        )

        assert (
            len(
                returned_schema["properties"]["fuels"]["items"]["properties"][
                    "fuelType"
                ]["properties"]["fuelName"]["enum"]
            )
            > 0
        )
        assert (
            returned_schema["properties"]["fuels"]["items"]["properties"]["emissions"][
                "items"
            ]["properties"]["gasType"]["enum"]
            == self.gas_type_enum
        )
        assert (
            returned_schema["properties"]["fuels"]["items"]["properties"]["emissions"][
                "items"
            ]["dependencies"]
            == self.gas_type_one_of
        )

    def test_handle_source_type_schema_with_no_fuel_nor_unit(self):
        json_schema = {
            "properties": {
                "emissions": {
                    "items": {
                        "properties": {"gasType": {"enum": []}},
                        "dependencies": {},
                    }
                },
            }
        }
        source_type_schema = prepare_recipe(
            "reporting.tests.utils.activity_source_type_json_schema",
            json_schema=json_schema,
            has_unit=False,
            has_fuel=False,
        )

        returned_schema = handle_source_type_schema(
            source_type_schema, self.gas_type_enum, self.gas_type_one_of
        )

        assert (
            returned_schema["properties"]["emissions"]["items"]["properties"][
                "gasType"
            ]["enum"]
            == self.gas_type_enum
        )
        assert (
            returned_schema["properties"]["emissions"]["items"]["dependencies"]
            == self.gas_type_one_of
        )

    def test_form_builder_uses_cache(self):
        mock_cache = MagicMock()
        caches["form_builder"] = mock_cache

        config_id = Configuration.objects.first().id
        activity_id = Activity.objects.first().id
        source_type_id = SourceType.objects.first().id

        # Nothing in cache, so the 'set' method is called
        mock_cache.get.return_value = None
        build_source_type_schema(config_id, activity_id, source_type_id, False)

        assert len(mock_cache.get.mock_calls) == 1
        mock_cache.get.assert_called_once_with(
            f"{config_id}-{activity_id}-{source_type_id}-False"
        )
        assert len(mock_cache.set.mock_calls) == 1

        mock_cache.reset_mock()

        # Something in cache, so the 'set' method is not called
        # And we return the cached value
        mock_cache.get.return_value = "cached"
        return_value = build_source_type_schema(
            config_id, activity_id, source_type_id, False
        )
        assert return_value == "cached"
        assert len(mock_cache.get.mock_calls) == 1
        assert len(mock_cache.set.mock_calls) == 0

    @pytest.mark.parametrize("first_flag", [True, False])
    def test_form_builder_cache_is_keyed_by_not_applicable_flag(self, first_flag):
        original_cache = caches["form_builder"]
        caches["form_builder"] = LocMemCache("test-form-builder", {"TIMEOUT": None})
        try:
            config_id = Configuration.objects.first().id
            activity_id = Activity.objects.first().id
            source_type_id = SourceType.objects.first().id

            results = {}
            for flag in [first_flag, not first_flag]:
                results[flag] = json.dumps(
                    build_source_type_schema(
                        config_id, activity_id, source_type_id, flag
                    )
                )

            assert "Not Applicable" in results[True]
            assert "Not Applicable" not in results[False]
        finally:
            caches["form_builder"] = original_cache

    def test_build_schema_fallback_no_activityjsonschema(self):
        mock_cache = MagicMock()
        caches["form_builder"] = mock_cache

        config_id = 1
        activity_id = 1
        source_types = []
        facility_id = str(uuid.uuid4())
        report_version_id = 1

        _activity, _ = Activity.objects.update_or_create(
            id=activity_id, defaults={"name": "Test Activity"}
        )

        ActivityJsonSchema.objects.filter(activity_id=activity_id).delete()

        mock_cache.get.return_value = None
        result = build_schema(
            config_id, activity_id, source_types, facility_id, report_version_id
        )
        result_schema = json.loads(result)

        # Assertions for fallback schema
        assert result_schema["schema"]["isFallbackSchema"] is True
        assert result_schema["schema"]["title"] == "Test Activity"
        assert "description" in result_schema["schema"]["properties"]
        assert result_schema["schema"]["properties"]["description"]["type"] == "string"
        assert result_schema["schema"]["properties"]["description"]["readOnly"] is True


class TestHandleGasTypes:
    """
    Tests for the handle_gas_types function, focused on the 'emission' property
    that is added to each gas type schema entry.
    """

    def _call_handle_gas_types(self, chemical_formula: str = "CO2") -> dict:
        """
        Helper that calls handle_gas_types with a single mocked gas type and
        returns the resulting gas_type_one_of dict.

        The internal ConfigurationElement DB query and handle_methodologies are
        both mocked so the tests focus purely on schema-building logic.
        """
        gas_type_id = 1

        # Represents the QuerySet item passed in as config_element_for_gas_types
        mock_config_elem = MagicMock()
        mock_config_elem.gas_type_id = gas_type_id
        mock_config_elem.gas_type.chemical_formula = chemical_formula

        # Represents a ConfigurationElement returned by the internal DB fetch;
        # gas_type_id must match so fetched_config_map is populated correctly.
        mock_fetched_elem = MagicMock()
        mock_fetched_elem.gas_type_id = gas_type_id

        gas_type_enum: list = []
        gas_type_one_of: dict = {"gasType": {"oneOf": []}}

        with (
            patch(
                "reporting.service.form_builder_service.ConfigurationElement"
            ) as mock_ce,
            patch("reporting.service.form_builder_service.handle_methodologies"),
        ):
            mock_ce.objects.select_related.return_value.prefetch_related.return_value.filter.return_value = [
                mock_fetched_elem
            ]

            handle_gas_types(
                MagicMock(),  # source_type_schema (unused by the logic under test)
                gas_type_enum,
                gas_type_one_of,
                [mock_config_elem],
                activity_id=1,
                source_type_id=1,
                config_id=1,
                add_not_applicable_methodology=False,
            )

        return gas_type_one_of

    def test_handle_gas_types_adds_emission_property(self):
        """handle_gas_types should add an 'emission' key to the gas type schema."""
        gas_type_one_of = self._call_handle_gas_types()
        schema_properties = gas_type_one_of["gasType"]["oneOf"][0]["properties"]
        assert "emission" in schema_properties

    def test_handle_gas_types_emission_title_includes_chemical_formula(self):
        """The emission title should dynamically include the gas type chemical formula."""
        chemical_formula = "CO2"
        gas_type_one_of = self._call_handle_gas_types(chemical_formula)
        emission = gas_type_one_of["gasType"]["oneOf"][0]["properties"]["emission"]
        assert chemical_formula in emission["title"]

    def test_handle_gas_types_emission_type_is_number(self):
        """The emission property should declare type 'number'."""
        gas_type_one_of = self._call_handle_gas_types()
        emission = gas_type_one_of["gasType"]["oneOf"][0]["properties"]["emission"]
        assert emission["type"] == "number"

    def test_handle_gas_types_emission_minimum_is_zero(self):
        """The emission property should enforce a minimum value of 0."""
        gas_type_one_of = self._call_handle_gas_types()
        emission = gas_type_one_of["gasType"]["oneOf"][0]["properties"]["emission"]
        assert emission["minimum"] == 0
