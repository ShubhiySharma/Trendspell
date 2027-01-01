from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator


class StrictModel(BaseModel):
    model_config = ConfigDict(extra="forbid", allow_inf_nan=False)


class Verification(StrictModel):
    status: Literal[
        "verified",
        "partially_verified",
        "access_unconfirmed",
        "awaiting_file_verification",
    ]
    verified_fields: list[str]
    pending_fields: list[str]


class Relevance(StrictModel):
    population: str
    behavioural: str


class RegistryDataset(StrictModel):
    dataset_id: str = Field(min_length=1)
    dataset_name: str = Field(min_length=1)
    official_source: str = Field(min_length=1)
    collection_year: str = Field(min_length=1)
    geographic_coverage: str = Field(min_length=1)
    population_represented: str = Field(min_length=1)
    available_variables: list[str]
    data_format: list[str]
    access_requirements: str = Field(min_length=1)
    licence_information: str = Field(min_length=1)
    permitted_usage: str = Field(min_length=1)
    known_limitations: list[str]
    relevance: Relevance
    verification: Verification


class DataRegistry(StrictModel):
    schema_version: Literal["1.0"]
    datasets: list[RegistryDataset]

    @model_validator(mode="after")
    def unique_dataset_ids(self) -> "DataRegistry":
        ids = [dataset.dataset_id for dataset in self.datasets]
        if len(ids) != len(set(ids)):
            raise ValueError("dataset_id values must be unique")
        return self

    def get(self, dataset_id: str) -> RegistryDataset:
        for dataset in self.datasets:
            if dataset.dataset_id == dataset_id:
                return dataset
        raise KeyError(f"source_id {dataset_id!r} is not in the dataset registry")


class ReferenceDenominator(StrictModel):
    label: str = Field(min_length=1)
    value: float = Field(gt=0)
    unit: str = Field(min_length=1)


class BenchmarkDimension(StrictModel):
    dimension_id: str = Field(min_length=1)
    label: str = Field(min_length=1)
    population_field: str = Field(min_length=1)
    source_variable: str = Field(min_length=1)
    value_mapping: dict[str, str]
    reference_denominator: ReferenceDenominator
    reference_counts: dict[str, float]
    reference_missing_count: float = Field(default=0, ge=0)
    missing_data_treatment: Literal["exclude", "include_category"]
    missing_category: str | None = None
    transformation: str = Field(min_length=1)
    assumptions: list[str] = Field(default_factory=list)

    @model_validator(mode="after")
    def validate_counts_and_missing_policy(self) -> "BenchmarkDimension":
        if not self.value_mapping:
            raise ValueError("value_mapping must not be empty")
        if any(not source.strip() or not target.strip() for source, target in self.value_mapping.items()):
            raise ValueError("value_mapping keys and category labels must not be blank")
        if not self.reference_counts:
            raise ValueError("reference_counts must not be empty")
        if any(not key.strip() for key in self.reference_counts):
            raise ValueError("reference category names must not be blank")
        if any(value < 0 for value in self.reference_counts.values()):
            raise ValueError("reference category counts must be non-negative")
        total = sum(self.reference_counts.values())
        if abs(total - self.reference_denominator.value) > max(1e-8, total * 1e-8):
            raise ValueError(
                "reference category counts must sum to reference_denominator.value"
            )
        if self.missing_data_treatment == "include_category":
            if not self.missing_category:
                raise ValueError(
                    "missing_category is required when missing_data_treatment is include_category"
                )
            if self.missing_category not in self.reference_counts:
                raise ValueError(
                    "included missing_category must have an explicit reference count"
                )
        elif self.missing_category is not None:
            raise ValueError(
                "missing_category must be null when missing_data_treatment is exclude"
            )
        return self


class BenchmarkDefinition(StrictModel):
    schema_version: Literal["1.0"]
    benchmark_id: str = Field(min_length=1)
    source_id: str = Field(min_length=1)
    dataset_year: str = Field(min_length=1)
    geographic_scope: str = Field(min_length=1)
    population_definition_id: str = Field(min_length=1)
    population_definition: str = Field(min_length=1)
    evidence_class: Literal[
        "published_aggregate",
        "authorised_derived_aggregate",
        "synthetic_test_fixture",
    ]
    dimensions: list[BenchmarkDimension] = Field(min_length=1)

    @model_validator(mode="after")
    def unique_dimension_ids(self) -> "BenchmarkDefinition":
        ids = [dimension.dimension_id for dimension in self.dimensions]
        if len(ids) != len(set(ids)):
            raise ValueError("dimension_id values must be unique")
        return self
