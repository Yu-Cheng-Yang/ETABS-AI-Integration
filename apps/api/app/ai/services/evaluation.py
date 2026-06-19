from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class EvaluationCase:
    name: str
    description: str
    expected: dict[str, Any]


def score_expected_fields(actual: dict[str, Any], expected: dict[str, Any]) -> dict[str, Any]:
    total = len(expected)
    matched = 0
    mismatches = []
    for key, expected_value in expected.items():
        actual_value = actual.get(key)
        if actual_value == expected_value:
            matched += 1
        else:
            mismatches.append(
                {
                    "field": key,
                    "expected": expected_value,
                    "actual": actual_value,
                }
            )

    return {
        "score": matched / total if total else 1.0,
        "matched": matched,
        "total": total,
        "mismatches": mismatches,
    }
