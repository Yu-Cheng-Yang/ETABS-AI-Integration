import argparse
import json
import shutil
from pathlib import Path
from typing import Any
from uuid import uuid4
from datetime import datetime, timezone

from app.agents.intake_agent import run_intake_agent
from app.agents.parsing_agent import run_parsing_agent
from app.ai.diagnostics import get_ai_provider_diagnostics
from app.ai.services.evaluation import score_expected_fields

CASES_DIR = Path(__file__).parent / "cases"
REPO_ROOT = Path(__file__).resolve().parents[5]
DEFAULT_REPORT_DIR = REPO_ROOT / "tmp" / "evals"


def load_cases(
    cases_dir: Path = CASES_DIR,
    case_name: str | None = None,
    limit: int | None = None,
) -> list[dict[str, Any]]:
    cases = [
        json.loads(path.read_text(encoding="utf-8"))
        for path in sorted(cases_dir.glob("*.json"))
    ]
    if case_name:
        cases = [case for case in cases if case["name"] == case_name]
    if limit is not None:
        cases = cases[:limit]
    return cases


def flatten_actual(brief: dict[str, Any], draft: dict[str, Any]) -> dict[str, Any]:
    model = draft["model"]
    grid = model["grid"]
    return {
        "brief": {
            "units": brief.get("units"),
            "structural_system": brief.get("structural_system"),
            "location": brief.get("location"),
            "design_code": brief.get("design_code"),
            "building_type": brief.get("building_type"),
            "story_count": brief.get("story_count"),
            "typical_story_height": brief.get("typical_story_height"),
            "material_system": brief.get("material_system"),
            "lateral_system": brief.get("lateral_system"),
        },
        "model": {
            "units": model.get("units"),
            "structural_system": model.get("structural_system"),
            "story_count": len(model.get("stories", [])),
            "x_bay_count": len(grid.get("x_spacing_m", [])),
            "y_bay_count": len(grid.get("y_spacing_m", [])),
            "load_pattern_names": [
                pattern.get("name") for pattern in model.get("load_patterns", [])
            ],
            "load_case_count": len(model.get("load_cases", [])),
            "load_combination_count": len(model.get("load_combinations", [])),
            "slab_system_type": model.get("slab_system", {}).get("system_type"),
            "support_count": len(model.get("supports", [])),
            "design_code": model.get("design_criteria", {}).get("design_code"),
        },
        "missing_information": brief.get("missing_information", []),
    }


def score_contains(actual_values: list[str], expected_substrings: list[str]) -> dict[str, Any]:
    matched = 0
    mismatches = []
    joined_actual = "\n".join(actual_values).lower()
    for expected in expected_substrings:
        if expected.lower() in joined_actual:
            matched += 1
        else:
            mismatches.append({"expected_contains": expected, "actual": actual_values})

    total = len(expected_substrings)
    return {
        "score": matched / total if total else 1.0,
        "matched": matched,
        "total": total,
        "mismatches": mismatches,
    }


def score_case(case: dict[str, Any]) -> dict[str, Any]:
    brief = run_intake_agent(project_id=uuid4(), description=case["description"])
    draft = run_parsing_agent(brief)
    actual = flatten_actual(brief, draft)
    expected = case["expected"]

    brief_score = score_expected_fields(actual["brief"], expected.get("brief", {}))
    model_score = score_expected_fields(actual["model"], expected.get("model", {}))
    missing_score = score_contains(
        actual["missing_information"],
        expected.get("missing_information_contains", []),
    )
    model_contains_score = score_list_contains(
        actual["model"],
        expected.get("model_contains", {}),
    )

    total_matched = brief_score["matched"] + model_score["matched"] + missing_score["matched"]
    total_matched += model_contains_score["matched"]
    total_fields = brief_score["total"] + model_score["total"] + missing_score["total"]
    total_fields += model_contains_score["total"]

    return {
        "name": case["name"],
        "score": total_matched / total_fields if total_fields else 1.0,
        "matched": total_matched,
        "total": total_fields,
        "sections": {
            "brief": brief_score,
            "model": model_score,
            "model_contains": model_contains_score,
            "missing_information": missing_score,
        },
        "actual": actual,
    }


def score_list_contains(actual: dict[str, Any], expected: dict[str, list[Any]]) -> dict[str, Any]:
    matched = 0
    total = 0
    mismatches = []
    for field, expected_values in expected.items():
        actual_values = actual.get(field, [])
        total += len(expected_values)
        for expected_value in expected_values:
            if expected_value in actual_values:
                matched += 1
            else:
                mismatches.append(
                    {
                        "field": field,
                        "expected_contains": expected_value,
                        "actual": actual_values,
                    }
                )
    return {
        "score": matched / total if total else 1.0,
        "matched": matched,
        "total": total,
        "mismatches": mismatches,
    }


def failed_case_result(case: dict[str, Any], error: Exception) -> dict[str, Any]:
    return {
        "name": case["name"],
        "score": 0.0,
        "matched": 0,
        "total": 0,
        "error": str(error),
        "sections": {},
        "actual": {},
    }


def run_eval_suite(
    case_name: str | None = None,
    limit: int | None = None,
    continue_on_error: bool = True,
) -> dict[str, Any]:
    results = []
    for case in load_cases(case_name=case_name, limit=limit):
        try:
            results.append(score_case(case))
        except Exception as exc:
            if not continue_on_error:
                raise
            results.append(failed_case_result(case, exc))

    total_matched = sum(result["matched"] for result in results)
    total_fields = sum(result["total"] for result in results)
    diagnostics = get_ai_provider_diagnostics()
    errors = [result for result in results if "error" in result]
    return {
        "metadata": {
            "created_at": datetime.now(timezone.utc).isoformat(),
            "case": case_name,
            "limit": limit,
            "case_count": len(results),
            "error_count": len(errors),
            "provider": diagnostics["effective_provider"],
            "configured_provider": diagnostics["configured_provider"],
            "model": diagnostics["model"],
            "has_api_key": diagnostics["has_api_key"],
        },
        "score": total_matched / total_fields if total_fields else 1.0,
        "matched": total_matched,
        "total": total_fields,
        "results": results,
    }


def report_filename(suite: dict[str, Any]) -> str:
    metadata = suite["metadata"]
    timestamp = metadata["created_at"].replace(":", "").replace("-", "")
    timestamp = timestamp.replace(".", "").replace("+", "z")
    provider = safe_filename(metadata["provider"])
    model = safe_filename(metadata["model"])
    scope = safe_filename(metadata["case"] or f"{metadata['case_count']}-cases")
    return f"{provider}-{model}-{scope}-{timestamp}.json"


def safe_filename(value: Any) -> str:
    text = str(value)
    return "".join(char if char.isalnum() or char in {"-", "_"} else "-" for char in text)


def save_report(suite: dict[str, Any], report_dir: Path = DEFAULT_REPORT_DIR) -> Path:
    report_dir.mkdir(parents=True, exist_ok=True)
    report_path = report_dir / report_filename(suite)
    report_path.write_text(json.dumps(suite, indent=2), encoding="utf-8")

    metadata = suite["metadata"]
    latest_name = f"{safe_filename(metadata['provider'])}-latest.json"
    shutil.copyfile(report_path, report_dir / latest_name)
    return report_path


def main() -> None:
    parser = argparse.ArgumentParser(description="Run ETABS AI extraction evals.")
    parser.add_argument("--json", action="store_true", help="Print full JSON results.")
    parser.add_argument("--save", action="store_true", help="Save JSON report to tmp/evals.")
    parser.add_argument(
        "--report-dir",
        default=str(DEFAULT_REPORT_DIR),
        help="Directory for saved eval reports.",
    )
    parser.add_argument("--case", help="Run one eval case by name.")
    parser.add_argument("--limit", type=int, help="Run only the first N eval cases.")
    parser.add_argument(
        "--fail-fast",
        action="store_true",
        help="Stop on the first provider or scoring error.",
    )
    args = parser.parse_args()

    suite = run_eval_suite(
        case_name=args.case,
        limit=args.limit,
        continue_on_error=not args.fail_fast,
    )
    if args.json:
        print(json.dumps(suite, indent=2))
        return

    metadata = suite["metadata"]
    print(
        "Provider: "
        f"{metadata['provider']} / {metadata['model']} "
        f"({metadata['case_count']} case(s), {metadata['error_count']} error(s))"
    )
    print(f"Overall: {suite['score']:.0%} ({suite['matched']}/{suite['total']})")
    for result in suite["results"]:
        print(f"- {result['name']}: {result['score']:.0%} ({result['matched']}/{result['total']})")
        if "error" in result:
            print(f"  error: {result['error']}")
            continue
        for section in result["sections"].values():
            for mismatch in section["mismatches"]:
                print(f"  mismatch: {mismatch}")

    if args.save:
        report_path = save_report(suite, Path(args.report_dir))
        print(f"Saved: {report_path}")


if __name__ == "__main__":
    main()
