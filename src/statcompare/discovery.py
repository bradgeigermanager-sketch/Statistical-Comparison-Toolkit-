"""Conservative structural discovery for Python data objects."""

from __future__ import annotations

from collections import Counter
from dataclasses import asdict, dataclass
from typing import Any


@dataclass(frozen=True)
class FieldObservation:
    """Observed properties of a field at a path."""

    path: str
    observed_types: tuple[str, ...]
    count: int
    missing_count: int


@dataclass(frozen=True)
class DiscoveryReport:
    """Structural summary of one input object."""

    fields: tuple[FieldObservation, ...]
    warnings: tuple[str, ...] = ()

    def to_dict(self) -> dict[str, Any]:
        return {
            "fields": [asdict(field) for field in self.fields],
            "warnings": list(self.warnings),
        }


def _type_name(value: Any) -> str:
    return type(value).__name__


def discover_schema(data: Any) -> DiscoveryReport:
    """Describe fields in a mapping or sequence of mappings.

    For a sequence, keys are unioned across records. Missing keys and explicit
    None values are counted as missing. Nested mappings are traversed using
    dotted paths. Non-mapping input produces a root-level observation.
    """
    if isinstance(data, dict):
        records = [data]
    elif isinstance(data, (list, tuple)) and all(isinstance(row, dict) for row in data):
        records = list(data)
    else:
        return DiscoveryReport(
            fields=(FieldObservation(
                path="$",
                observed_types=(_type_name(data),),
                count=1,
                missing_count=int(data is None),
            ),),
            warnings=(
                "Input is not a mapping or a sequence of mappings; "
                "only root type was observed."
            ),
        )

    if not records:
        return DiscoveryReport(fields=(), warnings=("Input record sequence is empty.",))

    paths: set[str] = set()

    def collect(mapping: dict[str, Any], prefix: str = "") -> None:
        for key, value in mapping.items():
            path = f"{prefix}.{key}" if prefix else str(key)
            paths.add(path)
            if isinstance(value, dict):
                collect(value, path)

    for record in records:
        collect(record)

    observations: list[FieldObservation] = []
    for path in sorted(paths):
        values: list[Any] = []
        missing = 0
        for record in records:
            current: Any = record
            found = True
            for segment in path.split("."):
                if not isinstance(current, dict) or segment not in current:
                    found = False
                    break
                current = current[segment]
            if not found or current is None:
                missing += 1
            else:
                values.append(current)
        type_counts = Counter(_type_name(value) for value in values)
        observations.append(FieldObservation(
            path=path,
            observed_types=tuple(sorted(type_counts)),
            count=len(records),
            missing_count=missing,
        ))

    warnings = tuple(
        f"Field '{field.path}' contains mixed observed types."
        for field in observations if len(field.observed_types) > 1
    )
    return DiscoveryReport(fields=tuple(observations), warnings=warnings)
