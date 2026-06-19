from copy import deepcopy
from typing import Any


STRUCTURAL_SYSTEM_ALIASES = {
    "concrete frame": "concrete moment frame",
    "concrete moment frame": "concrete moment frame",
    "rc frame": "concrete moment frame",
    "reinforced concrete frame": "concrete moment frame",
    "reinforced concrete moment frame": "concrete moment frame",
    "steel frame": "steel frame",
    "steel moment frame": "steel frame",
    "steel braced frame": "steel frame",
    "shear wall": "shear wall",
    "shear wall system": "shear wall",
    "wall system": "shear wall",
}


def normalize_ai_payload(payload: dict[str, Any]) -> dict[str, Any]:
    normalized = deepcopy(payload)
    _normalize_structural_system(normalized)
    return normalized


def normalize_ai_payload_for_task(
    payload: dict[str, Any],
    *,
    task: str,
    metadata: dict[str, Any],
) -> dict[str, Any]:
    normalized = normalize_ai_payload(payload)
    if task == "intake":
        _normalize_project_brief(normalized, metadata)
    if task == "parse_structural_model":
        _normalize_draft_structural_model(normalized, metadata)
    return normalized


def _normalize_structural_system(payload: dict[str, Any]) -> None:
    if "structural_system" in payload:
        payload["structural_system"] = normalize_structural_system(
            payload.get("structural_system")
        )
    model = payload.get("model")
    if isinstance(model, dict) and "structural_system" in model:
        model["structural_system"] = normalize_structural_system(
            model.get("structural_system")
        )


def normalize_structural_system(value: Any) -> Any:
    if not isinstance(value, str):
        return value
    key = " ".join(value.lower().strip().split())
    return STRUCTURAL_SYSTEM_ALIASES.get(key, key)


def _normalize_project_brief(payload: dict[str, Any], metadata: dict[str, Any]) -> None:
    if "project_id" not in payload and "project_id" in metadata:
        payload["project_id"] = metadata["project_id"]
    if "description" not in payload:
        payload["description"] = metadata.get("description") or _metadata_description(metadata)

    if isinstance(payload.get("plan_dimensions"), str):
        payload["plan_dimensions"] = _parse_dimension_pair(payload["plan_dimensions"])
    if isinstance(payload.get("grid_spacing"), str):
        payload["grid_spacing"] = _parse_single_spacing(payload["grid_spacing"])


def _normalize_draft_structural_model(payload: dict[str, Any], metadata: dict[str, Any]) -> None:
    brief = metadata.get("brief", {})
    payload.setdefault("project_id", brief.get("project_id", "unassigned"))
    payload.setdefault("brief_id", brief.get("brief_id"))
    payload.setdefault("source_prompt", brief.get("description"))
    model = payload.get("model")
    if not isinstance(model, dict):
        return
    if isinstance(model.get("grid"), str):
        model["grid"] = {"x_spacing_m": [], "y_spacing_m": []}
    if isinstance(model.get("slab_system"), str):
        model["slab_system"] = {"system_type": model["slab_system"]}
    model.setdefault("assumptions", brief.get("assumptions", []))


def _metadata_description(metadata: dict[str, Any]) -> str:
    brief = metadata.get("brief", {})
    if isinstance(brief, dict):
        return brief.get("description", "")
    return ""


def _parse_dimension_pair(value: str) -> dict[str, Any]:
    import re

    match = re.search(
        r"(\d+(?:\.\d+)?)\s*(m|ft)?\s*(?:x|by)\s*(\d+(?:\.\d+)?)\s*(m|ft)?",
        value.lower(),
    )
    if not match:
        return {"raw": value}
    return {
        "length": float(match.group(1)),
        "width": float(match.group(3)),
        "unit": match.group(2) or match.group(4),
    }


def _parse_single_spacing(value: str) -> dict[str, Any]:
    import re

    match = re.search(r"(\d+(?:\.\d+)?)\s*(m|ft)?", value.lower())
    if not match:
        return {"raw": value}
    return {"typical": float(match.group(1)), "unit": match.group(2), "uniform": True}
