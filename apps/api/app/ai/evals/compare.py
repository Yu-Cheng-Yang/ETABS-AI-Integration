import argparse
import json
from pathlib import Path
from typing import Any


def load_report(path: str) -> dict[str, Any]:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def result_map(report: dict[str, Any]) -> dict[str, dict[str, Any]]:
    return {result["name"]: result for result in report.get("results", [])}


def collect_mismatches(result: dict[str, Any]) -> list[dict[str, Any]]:
    mismatches = []
    for section_name, section in result.get("sections", {}).items():
        for mismatch in section.get("mismatches", []):
            mismatches.append({"section": section_name, **mismatch})
    if "error" in result:
        mismatches.append({"section": "error", "error": result["error"]})
    return mismatches


def compare_reports(base: dict[str, Any], candidate: dict[str, Any]) -> dict[str, Any]:
    base_results = result_map(base)
    candidate_results = result_map(candidate)
    case_names = sorted(set(base_results) | set(candidate_results))

    cases = []
    for name in case_names:
        base_case = base_results.get(name)
        candidate_case = candidate_results.get(name)
        cases.append(
            {
                "name": name,
                "base_score": base_case.get("score") if base_case else None,
                "candidate_score": candidate_case.get("score") if candidate_case else None,
                "delta": (
                    candidate_case.get("score") - base_case.get("score")
                    if base_case and candidate_case
                    else None
                ),
                "base_mismatches": collect_mismatches(base_case) if base_case else [],
                "candidate_mismatches": (
                    collect_mismatches(candidate_case) if candidate_case else []
                ),
            }
        )

    return {
        "base": base.get("metadata", {}),
        "candidate": candidate.get("metadata", {}),
        "base_score": base.get("score"),
        "candidate_score": candidate.get("score"),
        "delta": candidate.get("score", 0) - base.get("score", 0),
        "cases": cases,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Compare two ETABS AI eval reports.")
    parser.add_argument("base_report")
    parser.add_argument("candidate_report")
    parser.add_argument("--json", action="store_true", help="Print full JSON comparison.")
    args = parser.parse_args()

    comparison = compare_reports(
        load_report(args.base_report),
        load_report(args.candidate_report),
    )

    if args.json:
        print(json.dumps(comparison, indent=2))
        return

    base = comparison["base"]
    candidate = comparison["candidate"]
    print(
        f"Base: {base.get('provider')} / {base.get('model')} "
        f"{comparison['base_score']:.0%}"
    )
    print(
        f"Candidate: {candidate.get('provider')} / {candidate.get('model')} "
        f"{comparison['candidate_score']:.0%}"
    )
    print(f"Delta: {comparison['delta']:+.0%}")
    for case in comparison["cases"]:
        delta = case["delta"]
        delta_text = "n/a" if delta is None else f"{delta:+.0%}"
        print(
            f"- {case['name']}: "
            f"{case['base_score'] if case['base_score'] is not None else 'n/a'} -> "
            f"{case['candidate_score'] if case['candidate_score'] is not None else 'n/a'} "
            f"({delta_text})"
        )
        if case["candidate_mismatches"]:
            for mismatch in case["candidate_mismatches"]:
                print(f"  candidate mismatch: {mismatch}")


if __name__ == "__main__":
    main()
