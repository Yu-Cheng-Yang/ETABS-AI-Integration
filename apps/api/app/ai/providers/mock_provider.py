import re
from typing import Any
from uuid import uuid4

from app.ai.providers.base import AIRequest, AIResponse


class MockAIProvider:
    name = "mock"
    model = "mock-structural-extractor-v1"

    def generate_structured(self, request: AIRequest) -> AIResponse:
        description = self._latest_user_message(request).strip()
        if request.task == "intake":
            parsed = self._mock_project_brief(description, request.metadata)
        elif request.task == "parse_structural_model":
            parsed = self._mock_draft_structural_model(request.metadata)
        else:
            parsed = {}

        return AIResponse(
            provider=self.name,
            model=self.model,
            content="",
            parsed=parsed,
            usage={"mode": "deterministic_mock"},
            raw={},
        )

    def _latest_user_message(self, request: AIRequest) -> str:
        for message in reversed(request.messages):
            if message.role == "user":
                return message.content
        return ""

    def _mock_project_brief(self, description: str, metadata: dict[str, Any]) -> dict:
        lowered = description.lower()
        units = self._detect_units(lowered)
        if units == "kN-m" and not self._has_explicit_metric_units(lowered):
            units = metadata.get("suggested_defaults", {}).get("units") or units
        structural_system = None
        if "shear wall" in lowered:
            structural_system = "shear wall"
        elif any(term in lowered for term in ("rc", "concrete", "reinforced concrete")):
            structural_system = "concrete moment frame"
        elif "steel" in lowered:
            structural_system = "steel frame"
        building_type = self._detect_building_type(lowered)
        story_count = self._detect_story_count(lowered)
        story_height = self._detect_story_height(lowered)
        plan_dimensions = self._detect_plan_dimensions(lowered)
        grid_spacing = self._detect_grid_spacing(lowered)
        load_information = self._detect_load_information(lowered)

        missing_information = []
        if not self._has_design_code(lowered):
            missing_information.append("Design code was not specified.")
        if not self._has_gravity_load(lowered):
            missing_information.append("Gravity load criteria were not specified.")
        if not self._has_lateral_load(lowered):
            missing_information.append("Lateral load criteria were not specified.")

        return {
            "brief_id": str(uuid4()),
            "project_id": metadata["project_id"],
            "description": description,
            "units": units,
            "location": self._detect_location(description),
            "design_code": self._detect_design_code(description),
            "building_type": building_type,
            "plan_dimensions": plan_dimensions,
            "story_count": story_count,
            "typical_story_height": story_height,
            "grid_spacing": grid_spacing,
            "material_system": self._detect_material_system(lowered),
            "structural_system": structural_system,
            "lateral_system": self._detect_lateral_system(lowered, structural_system),
            "load_information": load_information,
            "analysis_intent": self._detect_analysis_intent(lowered),
            "missing_information": missing_information,
            "assumptions": [
                "Use a regular orthogonal grid unless the user specifies otherwise.",
                "Use preliminary member sizes for the first draft model.",
            ],
            "clarification_questions": self._clarification_questions(missing_information),
        }

    def _mock_draft_structural_model(self, metadata: dict[str, Any]) -> dict:
        brief = metadata["brief"]
        description = brief.get("description", "")
        lowered = description.lower()
        story_count = self._detect_story_count(lowered) or 3
        story_height = self._detect_story_height(lowered) or 3.5
        x_spacing, y_spacing = self._detect_grid(lowered)
        load_patterns = self._load_patterns_from_brief(brief)
        load_cases = [{"name": pattern["name"], "type": "linear_static", "load_patterns": [pattern["name"]]} for pattern in load_patterns]
        load_combinations = self._load_combinations(load_patterns)

        stories = []
        for index in range(story_count):
            stories.append(
                {
                    "name": f"Story {index + 1}",
                    "elevation_m": round(index * story_height, 3),
                    "height_m": story_height,
                }
            )

        structural_system = brief.get("structural_system") or "concrete moment frame"
        materials = [
            {"name": "C30", "type": "concrete", "compressive_strength_mpa": 30.0},
            {"name": "Rebar500", "type": "steel", "yield_strength_mpa": 500.0},
        ]
        frame_sections = [
            {
                "name": "Column600x600",
                "material": "C30",
                "section_type": "rectangular_column",
                "dimensions_mm": {"depth": 600.0, "width": 600.0},
            },
            {
                "name": "Beam300x600",
                "material": "C30",
                "section_type": "rectangular_beam",
                "dimensions_mm": {"depth": 600.0, "width": 300.0},
            },
        ]

        if "steel" in structural_system:
            materials = [{"name": "A992", "type": "steel", "yield_strength_mpa": 345.0}]
            frame_sections = [
                {
                    "name": "W310x60",
                    "material": "A992",
                    "section_type": "wide_flange",
                    "dimensions_mm": {"nominal_depth": 310.0},
                }
            ]

        return {
            "draft_id": str(uuid4()),
            "project_id": brief["project_id"],
            "brief_id": brief.get("brief_id"),
            "model": {
                "units": brief.get("units", "kN-m"),
                "structural_system": structural_system,
                "stories": stories,
                "grid": {"x_spacing_m": x_spacing, "y_spacing_m": y_spacing},
                "materials": materials,
                "frame_sections": frame_sections,
                "load_patterns": load_patterns,
                "load_cases": load_cases,
                "load_combinations": load_combinations,
                "slab_system": self._slab_system(lowered, materials[0]["name"]),
                "supports": [
                    {
                        "support_type": "fixed",
                        "location": "base",
                        "restrained_dofs": ["UX", "UY", "UZ", "RX", "RY", "RZ"],
                    }
                ],
                "design_criteria": {
                    "design_code": brief.get("design_code"),
                    "drift_limit": None,
                    "importance_category": None,
                    "site_class": None,
                },
                "modeling_scope": self._detect_analysis_intent(lowered) or ["gravity_model", "lateral_model"],
                "assumptions": brief.get("assumptions", []),
            },
            "confidence_by_category": {
                "units": 0.9,
                "stories": 0.8 if self._detect_story_count(lowered) else 0.55,
                "grid": 0.75,
                "materials": 0.65,
                "sections": 0.45,
                "loads": 0.2,
            },
            "ambiguities": [
                "Gravity, wind, and seismic loading criteria were not fully provided.",
                "Member sizes are preliminary assumptions.",
            ],
            "assumptions": brief.get("assumptions", []),
            "missing_information": brief.get("missing_information", []),
            "source_prompt": description,
            "retrieval_references": brief.get("knowledge_references", []),
        }

    def _detect_units(self, lowered: str) -> str:
        if any(term in lowered for term in ("kip-ft", "kip ft", " ft", " feet", " kip", " ksi")):
            return "kip-ft"
        return "kN-m"

    def _has_explicit_metric_units(self, lowered: str) -> bool:
        return bool(re.search(r"\b(k[nN]-m|kn-m|meter|metre|meters|metres)\b", lowered))

    def _has_design_code(self, lowered: str) -> bool:
        return bool(re.search(r"\b(nbcc|asce|aci|csa|ibc|code)\b", lowered))

    def _has_gravity_load(self, lowered: str) -> bool:
        return bool(re.search(r"\b(dead load|live load|dl|ll)\b", lowered))

    def _has_lateral_load(self, lowered: str) -> bool:
        return bool(re.search(r"\b(wind|seismic|earthquake)\b", lowered))

    def _detect_location(self, description: str) -> str | None:
        known_locations = ["Toronto", "Vancouver", "New York", "California", "Ontario"]
        for location in known_locations:
            if location.lower() in description.lower():
                return location
        return None

    def _detect_building_type(self, lowered: str) -> str | None:
        for building_type in ("office", "residential", "warehouse", "industrial", "parking"):
            if building_type in lowered:
                return building_type
        return None

    def _detect_material_system(self, lowered: str) -> str | None:
        if any(term in lowered for term in ("rc", "concrete", "reinforced concrete")):
            return "concrete"
        if "steel" in lowered:
            return "steel"
        return None

    def _detect_lateral_system(self, lowered: str, structural_system: str | None) -> str | None:
        if "shear wall" in lowered:
            return "shear wall"
        if "braced" in lowered:
            return "braced frame"
        if structural_system:
            return structural_system
        return None

    def _detect_design_code(self, description: str) -> str | None:
        patterns = ["NBCC", "CSA", "ASCE 7", "ACI 318", "AISC 360", "IBC"]
        for pattern in patterns:
            if pattern.lower() in description.lower():
                return pattern
        return None

    def _clarification_questions(self, missing_information: list[str]) -> list[str]:
        question_map = {
            "Design code was not specified.": "Which design code should be used?",
            "Gravity load criteria were not specified.": "What dead and live loads should be applied?",
            "Lateral load criteria were not specified.": "What wind or seismic criteria should be used?",
        }
        return [question_map[item] for item in missing_information if item in question_map]

    def _detect_story_count(self, lowered: str) -> int | None:
        match = re.search(r"(\d+)\s*[- ]?(story|stories|storey|storeys|floor|floors)", lowered)
        if match:
            return int(match.group(1))
        return None

    def _detect_story_height(self, lowered: str) -> float | None:
        match = re.search(r"(\d+(?:\.\d+)?)\s*m\s*(?:typical\s*)?(?:story|storey|floor|clear)?\s*height", lowered)
        if match:
            return float(match.group(1))
        return None

    def _detect_plan_dimensions(self, lowered: str) -> dict[str, float]:
        match = re.search(
            r"(\d+(?:\.\d+)?)\s*(m|ft)\s*(?:by|x)\s*(\d+(?:\.\d+)?)\s*(m|ft)",
            lowered,
        )
        if not match:
            return {}
        return {
            "length": float(match.group(1)),
            "width": float(match.group(3)),
            "unit": match.group(2),
        }

    def _detect_grid_spacing(self, lowered: str) -> dict[str, Any]:
        match = re.search(r"(\d+(?:\.\d+)?)\s*(m|ft)\s*(?:grid|bay|bay spacing)", lowered)
        if not match:
            return {}
        return {"typical": float(match.group(1)), "unit": match.group(2), "uniform": True}

    def _detect_load_information(self, lowered: str) -> dict[str, Any]:
        loads: dict[str, Any] = {}
        dead = re.search(r"(?:dead load|dl)\s*(?:=|of|:)?\s*(\d+(?:\.\d+)?)\s*(kpa|psf)?", lowered)
        live = re.search(r"(?:live load|ll)\s*(?:=|of|:)?\s*(\d+(?:\.\d+)?)\s*(kpa|psf)?", lowered)
        if dead:
            loads["dead_load"] = {"value": float(dead.group(1)), "unit": dead.group(2) or None}
        if live:
            loads["live_load"] = {"value": float(live.group(1)), "unit": live.group(2) or None}
        if "wind" in lowered:
            loads["wind"] = {"provided": True}
        if "seismic" in lowered or "earthquake" in lowered:
            loads["seismic"] = {"provided": True}
        if "snow" in lowered:
            loads["snow"] = {"provided": True}
        return loads

    def _detect_analysis_intent(self, lowered: str) -> list[str]:
        intents = []
        if "drift" in lowered:
            intents.append("drift_check")
        if "modal" in lowered:
            intents.append("modal_analysis")
        if "design" in lowered:
            intents.append("design_check")
        if "analysis" in lowered:
            intents.append("linear_static_analysis")
        return intents

    def _detect_grid(self, lowered: str) -> tuple[list[float], list[float]]:
        spacing_match = re.search(r"(\d+(?:\.\d+)?)\s*(?:m|ft)\s*(?:grid|bay|bay spacing)", lowered)
        spacing = float(spacing_match.group(1)) if spacing_match else 5.0

        dimension_match = re.search(
            r"(\d+(?:\.\d+)?)\s*(?:m|ft)\s*(?:by|x)\s*(\d+(?:\.\d+)?)\s*(?:m|ft)", lowered
        )
        if not dimension_match:
            return [spacing] * 6, [spacing] * 4

        length = float(dimension_match.group(1))
        width = float(dimension_match.group(2))
        x_bays = max(1, round(length / spacing))
        y_bays = max(1, round(width / spacing))
        return [spacing] * x_bays, [spacing] * y_bays

    def _load_patterns_from_brief(self, brief: dict[str, Any]) -> list[dict[str, Any]]:
        load_information = brief.get("load_information", {})
        patterns = [{"name": "DEAD", "type": "dead", "self_weight_multiplier": 1.0}]
        if "live_load" in load_information:
            patterns.append({"name": "LIVE", "type": "live", "self_weight_multiplier": 0.0})
        if "wind" in load_information:
            patterns.append({"name": "WIND", "type": "wind", "self_weight_multiplier": 0.0})
        if "seismic" in load_information:
            patterns.append({"name": "SEISMIC", "type": "seismic", "self_weight_multiplier": 0.0})
        if "snow" in load_information:
            patterns.append({"name": "SNOW", "type": "snow", "self_weight_multiplier": 0.0})
        return patterns

    def _load_combinations(self, load_patterns: list[dict[str, Any]]) -> list[dict[str, Any]]:
        names = {pattern["name"] for pattern in load_patterns}
        combinations = [{"name": "1.0D", "type": "linear_add", "factors": {"DEAD": 1.0}}]
        if "LIVE" in names:
            combinations.append({"name": "1.25D+1.5L", "type": "linear_add", "factors": {"DEAD": 1.25, "LIVE": 1.5}})
        if "WIND" in names:
            combinations.append({"name": "1.0D+1.0W", "type": "linear_add", "factors": {"DEAD": 1.0, "WIND": 1.0}})
        if "SEISMIC" in names:
            combinations.append({"name": "1.0D+1.0E", "type": "linear_add", "factors": {"DEAD": 1.0, "SEISMIC": 1.0}})
        return combinations

    def _slab_system(self, lowered: str, material: str) -> dict[str, Any]:
        system_type = "composite deck" if "steel" in lowered else "concrete slab"
        thickness = None
        match = re.search(r"(\d+(?:\.\d+)?)\s*mm\s*slab", lowered)
        if match:
            thickness = float(match.group(1))
        return {
            "system_type": system_type,
            "thickness_mm": thickness,
            "material": material,
            "assumptions": [] if thickness else ["Slab thickness was not specified."],
        }
